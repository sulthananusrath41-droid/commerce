from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from .models import User, Listing, Bid, Comment
from .forms import ListingForm

def index(request):
    listings = Listing.objects.filter(is_active=True)
    return render(request, "auctions/index.html", {
        "listings": listings
    })


def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")

def create_listing(request):
    if request.method == "POST":
        form = ListingForm(request.POST)
        if form.is_valid():
            listing = form.save(commit=False)
            listing.created_by = request.user
            listing.save()
            return HttpResponseRedirect(reverse("index"))
    else:
            form = ListingForm()
    return render(request, "auctions/create_listing.html", {
            "form": form
    })

def listing(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    bids = Bid.objects.filter(listing=listing)
    highest_bid = bids.order_by("-amount").first()
    comments = Comment.objects.filter(listing=listing)
    return render(request, "auctions/listing.html", {
        "listing": listing,
        "bids": bids,
        "highest_bid": highest_bid,
        "comments": comments
    })

def add_watchlist(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    request.user.watchlist.add(listing)
    return HttpResponseRedirect(reverse("listing", args=[listing_id]))

def remove_watchlist(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    request.user.watchlist.remove(listing)
    return HttpResponseRedirect(reverse("listing", args=[listing_id]))

def watchlist(request):
    watchlist = request.user.watchlist.all()
    return render(request, "auctions/watchlist.html", {
        "watchlist": watchlist
    })

def place_bid(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    if request.method == "POST":
        bid_amount = float(request.POST["bid_amount"])
    
        highest_bid = Bid.objects.filter(
        listing=listing).order_by("-amount").first()
    
        if highest_bid:
            current_price = highest_bid.amount
        else:
            current_price = listing.starting_bid

        if bid_amount > current_price:
            Bid.objects.create(
                bidder=request.user,
                listing=listing,
                amount=bid_amount)
        else:
            return render(request, "auctions/listing.html", {
                 "listing": listing,
                 "bids": bids,
                 "highest_bid": highest_bid,
                 "message": "Bid must be higher than the current bid."})
        
    return HttpResponseRedirect(reverse("listing", args=[listing_id]))

def add_comment(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    if request.method == "POST":
        content = request.POST["content"]
        Comment.objects.create(
            commenter=request.user,
            listing=listing,
            content=content
        )
        return HttpResponseRedirect(reverse("listing", args=[listing_id]))
    
def categories(request):
    categories = Listing.objects.values_list('category', flat=True).distinct()
    return render(request, "auctions/categories.html", {
        "categories": categories
    })

def category(request, category_name):
    listings = Listing.objects.filter(
        category=category_name,
        is_active=True
    )
    return render(request, "auctions/category.html", {
        "category_name": category_name,
        "listings": listings
    })

def close_listing(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    if request.method == "POST" and request.user == listing.created_by:
        listing.is_active = False
        listing.save()
    return HttpResponseRedirect(reverse("listing", args=[listing_id]))