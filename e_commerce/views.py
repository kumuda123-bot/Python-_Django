from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import ContactForm
from .models import Product


# ---------------- HOME ----------------

def home(request):
    # Fetch all products from backend database
    products = Product.objects.all()

    context = {
        "customer_name": "Kumuda Gautam",
        "product_count": str(products.count()),
        "products": products,
    }

    return render(request, "home.html", context)


# ---------------- ABOUT ----------------

def about(request):
    return render(request, "about.html")


# ---------------- CONTACT ----------------

def contact(request):

    if request.method == "POST":

        # Check whether the submitted form is feedback
        if request.POST.get("form_type") == "feedback":

            feedback_name = request.POST.get("feedback_name")
            feedback_email = request.POST.get("feedback_email")
            rating = request.POST.get("rating")
            feedback_message = request.POST.get("feedback_message")

            # For now, we simply print the feedback in the terminal
            print("----- NEW FEEDBACK -----")
            print("Name:", feedback_name)
            print("Email:", feedback_email)
            print("Rating:", rating)
            print("Feedback:", feedback_message)
            print("------------------------")

            return render(
                request,
                "contact.html",
                {
                    "form": ContactForm(),
                    "feedback_success": True,
                },
            )

        # Normal contact form
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()

            return render(
                request,
                "contact.html",
                {
                    "form": ContactForm(),
                    "success": True,
                },
            )

    else:
        form = ContactForm()

    return render(
        request,
        "contact.html",
        {
            "form": form,
        },
    )


# ---------------- COLLECTION ----------------

def collection(request):

    products = Product.objects.all()

    return render(
        request,
        "collection.html",
        {
            "products": products
        }
    )


# ---------------- CHECKOUT ----------------

def checkout(request, product_id):

    selected_product = get_object_or_404(
        Product,
        id=product_id
    )

    return render(
        request,
        "checkout.html",
        {
            "product": selected_product
        }
    )


# ---------------- USER DASHBOARD / DROPDOWN VIEWS ----------------

def profile_view(request):
    return render(request, "profile.html")


def orders_view(request):
    return render(request, "orders.html")


def wishlist_view(request):
    return render(request, "wishlist.html")


# ---------------- AUTHENTICATION (LOGIN / SIGNUP / LOGOUT) ----------------

def login_view(request):
    if request.method == "POST":
        action_type = request.POST.get("action_type")

        # Handle Login Submission
        if action_type == "login":
            username = request.POST.get("username")
            password = request.POST.get("password")
            user = authenticate(request, username=username, password=password)

            if user is not None:
                auth_login(request, user)
                return redirect("home")
            else:
                messages.error(request, "Invalid username or password.")

        # Handle Registration Submission
        elif action_type == "register":
            username = request.POST.get("username")
            email = request.POST.get("email")
            password = request.POST.get("password")
            confirm_password = request.POST.get("confirm_password")

            if password != confirm_password:
                messages.error(request, "Passwords do not match.")
            elif User.objects.filter(username=username).exists():
                messages.error(request, "Username is already taken.")
            elif User.objects.filter(email=email).exists():
                messages.error(request, "Email is already registered.")
            else:
                user = User.objects.create_user(username=username, email=email, password=password)
                auth_login(request, user)
                return redirect("home")

    return render(request, "login.html")


def logout_view(request):
    auth_logout(request)
    return redirect("home")