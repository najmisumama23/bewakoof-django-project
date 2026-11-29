# Bewakoof — Django Web Application Mini Project

## Project Title
**Bewakoof — Fashion E-Commerce Django Mini Project**

> Academic implementation inspired by the page structure and shopping flow of Bewakoof.com. This is not the official Bewakoof website and does not use the official site's source code, logo files, product database, or private assets.

## Objective
Build a connected multi-page Django website demonstrating URL routing, views, templates, template inheritance, static files, forms, server-side validation and real Django authentication.

## Pages
- `/` — Home
- `/men/` — Men's collection
- `/women/` — Women's collection
- `/product/1/` — Product details (IDs 1–8 available)
- `/about/` — About the academic project
- `/login/` — Login
- `/signup/` — Sign Up
- `/logout/` — Logout action

## Features
- Shared responsive header and footer using `base.html`
- Connected navigation using Django `{% url %}` tags
- Product listing cards and detail pages
- Original academic product mockup artwork stored as static SVG files
- Django built-in `User` model
- Password hashing through `User.objects.create_user()`
- Login through `authenticate()` and `login()`
- Logout support
- POST forms with `{% csrf_token %}`
- Server-side required-field checks
- Password confirmation validation
- Duplicate username/email validation
- Success and error messages
- Responsive CSS for desktop and smaller screens

## Technologies Used
- Python
- Django
- HTML5
- CSS3
- SQLite
- Django Authentication

## Project Structure
```text
Bewakoof_Django_Project/
├── manage.py
├── requirements.txt
├── bewakoof/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── store/
    ├── views.py
    ├── urls.py
    ├── models.py
    ├── templates/store/
    │   ├── base.html
    │   ├── home.html
    │   ├── category.html
    │   ├── product_card.html
    │   ├── product_detail.html
    │   ├── about.html
    │   ├── login.html
    │   └── signup.html
    └── static/store/
        ├── css/style.css
        └── images/
```

## How to Run on macOS / Windows / Linux
Open Terminal in this project folder.

### 1. Create a virtual environment
```bash
python3 -m venv venv
```

### 2. Activate it
macOS/Linux:
```bash
source venv/bin/activate
```

Windows PowerShell:
```powershell
venv\Scripts\Activate.ps1
```

### 3. Install Django
```bash
python3 -m pip install -r requirements.txt
```

### 4. Create database tables
```bash
python3 manage.py migrate
```

### 5. Start the server
```bash
python3 manage.py runserver
```

### 6. Open
`http://127.0.0.1:8000/`

## Authentication Test
1. Open **Sign Up**.
2. Create a username, email and password.
3. The site redirects to Login after successful registration.
4. Login using the username and password.
5. The header displays `Hi, username` and a Logout button.
6. Click Logout to end the session.

## Navigation Flow
```text
Home → Men → Product Detail
Home → Women → Product Detail
Home → About
Header → Login → Sign Up
Sign Up → Login
Login → Home after authentication
Every page → Home through BEWAKOOF® brand link
```

## Known Limitations / Future Improvements
- Products are demo data stored in Python rather than a custom Product database model.
- Add to Bag redirects to login and does not implement a shopping cart.
- No payment gateway or checkout is included.
- Search, wishlist and order management are outside the assignment scope.

## Submission Evidence
The `submission_screenshots/` folder contains preview images of the designed pages. For the required screen recording, run the project locally and record the flow described in `SCREEN_RECORDING_GUIDE.txt`.
