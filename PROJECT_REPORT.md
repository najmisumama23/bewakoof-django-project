# DJANGO WEB APPLICATION MINI PROJECT — REPORT

## 1. Project Title
**Bewakoof — Fashion E-Commerce Django Web Application**

## 2. Student Details
**Student Name:** ____________________  
**Roll Number:** ____________________  
**Section:** ____________________

## 3. Project Objective
The objective of this mini project is to create a multi-page fashion e-commerce website using Django. The project demonstrates Django URL routing, views, reusable templates, static files, HTML/CSS, form submission, validation and user authentication.

## 4. Website Theme / Reference
The project uses **Bewakoof.com** as the assigned reference for a fashion e-commerce theme. The implementation is independently built for academic use. It reproduces only the general idea of a fashion storefront—category navigation, product cards, product details and account access—rather than copying the official website's source code or proprietary assets.

## 5. Features and Page Descriptions
### Home
The root route `/` contains a promotional hero area, category navigation, men's products, women's products, account call-to-action and shared footer.

### Men's Collection
The `/men/` page displays a connected collection of men's demo products. Every product has a working View Product link.

### Women's Collection
The `/women/` page displays women's demo products using the same reusable card design.

### Product Detail
`/product/<id>/` displays the selected product, price, MRP, discount, size options and description.

### About
`/about/` explains the academic purpose, functionality and technology used.

### Sign Up
`/signup/` uses POST, CSRF protection and Django's built-in User model. It validates empty fields, password confirmation, duplicate usernames and duplicate emails. Passwords are hashed by Django.

### Login
`/login/` authenticates existing Django users and creates a logged-in session.

### Logout
`/logout/` safely logs the user out and returns them to Home.

## 6. Navigation Flow
Home → Men's Collection → Product Detail  
Home → Women's Collection → Product Detail  
Header → Login → Sign Up  
Sign Up → Login → Home  
All pages → Home through the website name in the header

## 7. Technologies Used
- Python
- Django
- HTML5
- CSS3
- SQLite
- Django template language
- Django authentication and messages framework

## 8. Django Project Structure
The project contains one Django project package (`bewakoof`) and one application (`store`). Shared layout is stored in `base.html`; child pages extend it. CSS and product mockup images are served from the app's static directory.

## 9. How to Run
1. Open Terminal inside `Bewakoof_Django_Project`.
2. Run `python3 -m venv venv`.
3. Run `source venv/bin/activate` on macOS/Linux.
4. Run `python3 -m pip install -r requirements.txt`.
5. Run `python3 manage.py migrate`.
6. Run `python3 manage.py runserver`.
7. Open `http://127.0.0.1:8000/`.

## 10. Screenshots
See the `submission_screenshots/` directory included in the submission package.

## 11. Known Limitations / Future Improvements
The application does not implement cart storage, checkout, payments, search or order management because those features are outside the mini-project requirements. A future version could create a Product model, Cart model and Order model and add search/filtering.
