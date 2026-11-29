from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render

PRODUCTS = [
    {'id': 1, 'name': 'Men Black Oversized Graphic T-Shirt', 'category': 'Men', 'price': 799, 'mrp': 1299, 'discount': 38, 'image': 'store/images/tee-black.svg', 'tag': 'Bestseller', 'description': 'Relaxed oversized T-shirt with a clean graphic print and soft everyday feel.'},
    {'id': 2, 'name': 'Men Olive Utility Oversized T-Shirt', 'category': 'Men', 'price': 899, 'mrp': 1499, 'discount': 40, 'image': 'store/images/tee-olive.svg', 'tag': 'New Drop', 'description': 'Olive oversized tee built for a laid-back streetwear look.'},
    {'id': 3, 'name': 'Men Charcoal Hoodie', 'category': 'Men', 'price': 1399, 'mrp': 2299, 'discount': 39, 'image': 'store/images/hoodie.svg', 'tag': 'Trending', 'description': 'Comfort-first charcoal hoodie with a roomy silhouette and minimal styling.'},
    {'id': 4, 'name': 'Men Black Cargo Joggers', 'category': 'Men', 'price': 1199, 'mrp': 1999, 'discount': 40, 'image': 'store/images/joggers.svg', 'tag': 'Popular', 'description': 'Utility-inspired cargo joggers with an easy everyday fit.'},
    {'id': 5, 'name': 'Women Lavender Oversized T-Shirt', 'category': 'Women', 'price': 749, 'mrp': 1199, 'discount': 38, 'image': 'store/images/tee-lavender.svg', 'tag': 'Bestseller', 'description': 'Lavender oversized tee with a relaxed fit for effortless casual styling.'},
    {'id': 6, 'name': 'Women Black Crop T-Shirt', 'category': 'Women', 'price': 649, 'mrp': 999, 'discount': 35, 'image': 'store/images/crop-black.svg', 'tag': 'New Drop', 'description': 'A versatile black crop T-shirt designed for simple everyday combinations.'},
    {'id': 7, 'name': 'Women Sage Hoodie', 'category': 'Women', 'price': 1299, 'mrp': 2099, 'discount': 38, 'image': 'store/images/hoodie-sage.svg', 'tag': 'Trending', 'description': 'Soft sage hoodie with a relaxed streetwear-inspired silhouette.'},
    {'id': 8, 'name': 'Women Wide-Leg Joggers', 'category': 'Women', 'price': 999, 'mrp': 1599, 'discount': 38, 'image': 'store/images/joggers-women.svg', 'tag': 'Popular', 'description': 'Comfortable wide-leg joggers made for casual daily wear.'},
]

def home(request):
    return render(request, 'store/home.html', {'featured': PRODUCTS[:4], 'women_featured': PRODUCTS[4:8]})

def men(request):
    return render(request, 'store/category.html', {'title': "MEN'S COLLECTION", 'subtitle': 'Everyday streetwear. Clean fits. No overthinking.', 'products': [p for p in PRODUCTS if p['category'] == 'Men']})

def women(request):
    return render(request, 'store/category.html', {'title': "WOMEN'S COLLECTION", 'subtitle': 'Fresh silhouettes built for everyday comfort.', 'products': [p for p in PRODUCTS if p['category'] == 'Women']})

def product_detail(request, product_id):
    product = next((p for p in PRODUCTS if p['id'] == product_id), None)
    if product is None:
        from django.http import Http404
        raise Http404('Product not found')
    return render(request, 'store/product_detail.html', {'product': product})

def about(request):
    return render(request, 'store/about.html')

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')
        if not username or not email or not password or not confirm_password:
            messages.error(request, 'All fields are required.')
        elif password != confirm_password:
            messages.error(request, 'Passwords do not match.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
        elif User.objects.filter(email=email).exists():
            messages.error(request, 'An account with this email already exists.')
        else:
            User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, 'Account created successfully. Please log in.')
            return redirect('login')
    return render(request, 'store/signup.html')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        if not username or not password:
            messages.error(request, 'Username and password are required.')
        else:
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}.')
                return redirect('home')
            messages.error(request, 'Invalid username or password.')
    return render(request, 'store/login.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')
