# Commerce — Online Auction Platform 

## What is this project?

Commerce is an online auction website, just like eBay. I built this project as part of Harvard University's CS50W — Web Programming with Python and JavaScript course. The idea is simple — users can come to this website, post items they want to sell, and other users can place bids on those items. The highest bidder wins the auction!
This project taught me how to build a real-world web application using Python and Django, with a proper database, user login system, and business logic.

## What can users do on this website?

**Without logging in**, users can:

- See all active auction listings on the home page
- Browse listings by category
- Click on any listing to see its details and current price

**After logging in**, users can do much more:

- **Create a Listing** — Any logged-in user can post a new item for auction. They fill in the item title, a description of the item, a starting bid price, an optional image URL, and an optional category like Fashion, Electronics, Toys, or Home.
- **Place a Bid** — When a user sees a listing they like, they can place a bid. But there are rules — the bid must be at least equal to the starting bid, and it must be higher than any previous bids. If someone tries to bid a lower amount, they get an error message.
- **Close an Auction** — The person who created the listing can close the auction whenever they want. When the auction closes, the highest bidder at that time becomes the winner.
- **Win an Auction** — If a user wins a closed auction, the listing page shows a message telling them they won.
- **Watchlist** — Users can save listings they are interested in by adding them to their personal Watchlist. They can remove items from the Watchlist anytime. The Watchlist page shows all saved listings in one place.
- **Comments** — Users can leave comments on any listing page. All comments are shown below the listing so everyone can read them.
- **Categories** — There is a Categories page that shows all available categories. When a user clicks on a category, they see only the listings in that category.

## Django Admin
This project uses Django's built-in Admin panel. The site administrator can log in to the admin panel and manage everything — view all listings, edit or delete bids, remove comments, and manage users. This is a powerful feature that Django provides for free and it makes managing the website very easy.

## Database Models
This project uses 4 main database models (think of models as tables in a database):

- **User** — Stores the registered users of the website. This model was already provided by Django.
- **Listing** — Stores all auction listings. Each listing has a title, description, starting bid, image, category, status (open or closed), and the user who created it.
- **Bid** — Stores all bids placed by users. Each bid is connected to a listing and a user, and stores the bid amount.
- **Comment** — Stores all comments made on listings. Each comment is connected to a listing and the user who wrote it.

These models are connected to each other using ForeignKey relationships — for example, each Bid is linked to one Listing, and each Comment is linked to one Listing and one User.

## Tech Stack

| Technology | What I used it for |
|---|---|
| Python | Main programming language |
| Django | Backend web framework |
| SQLite | Database to store all data |
| HTML & CSS | Building the web pages |
| Django ORM | Talking to the database without writing SQL |
| Django Admin | Managing data from admin panel |

## How to Run This Project
Follow these steps to run the project on your computer:

- **Step 1** — Clone the repository
git clone https://github.com/sulthananusrath41-droid/commerce.git
cd commerce
- **Step 2** — Install Django
pip install django
- **Step 3** — Run migrations (this sets up the database)
python manage.py makemigrations
python manage.py migrate
- **Step 4** — Create an admin account (optional, to access Django Admin)
python manage.py createsuperuser
- **Step 5** — Start the server
python manage.py runserver
- **Step 6** — Open in browser
Go to http://127.0.0.1:8000 in your browser and you will see the website!

## What I Learned
Building this project helped me understand many important backend development concepts:

- How to design a relational database with multiple connected models
- How to write Django views to handle different pages and actions
- How to use Django login_required to protect pages that need login
- How to write business logic — like checking if a bid is valid before saving it
- How to use Django Admin to manage website data easily
- How to handle session management — keeping track of which user is logged in
- How to filter and display data using Django ORM queries


## About the Course

This project is part of CS50W — Web Programming with Python and JavaScript, a free course offered by Harvard University on edX. The course covers Django, JavaScript, SQL, APIs, and more. I completed this project as part of my learning journey to become a backend developer.

*Built by Nusrath Sulthana S — BSc Computer Science With Data Science Graduate, Chennai*