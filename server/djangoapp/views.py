# Uncomment the required imports before adding the code

# from django.shortcuts import render
# from django.http import HttpResponseRedirect, HttpResponse
# from django.contrib.auth.models import User
# from django.shortcuts import get_object_or_404, render, redirect
# from django.contrib.auth import logout
# from django.contrib import messages
# from datetime import datetime

from django.http import JsonResponse
from django.contrib.auth import login, authenticate
import logging
import json
from django.views.decorators.csrf import csrf_exempt
# from .populate import initiate


# Get an instance of a logger
logger = logging.getLogger(__name__)


# Create your views here.

# Create a `login_request` view to handle sign in request
@csrf_exempt
def login_user(request):
    # Get username and password from request.POST dictionary
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    # Try to check if provide credential can be authenticated
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        # If user is valid, call login method to login current user
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)

# Create a `logout_request` view to handle sign out request
# def logout_request(request):
# ...

# Create a `registration` view to handle sign up request
# @csrf_exempt
# def registration(request):
# ...

# # Update the `get_dealerships` view to render the index page with
# a list of dealerships
# def get_dealerships(request):
# ...

# Create a `get_dealer_reviews` view to render the reviews of a dealer
# def get_dealer_reviews(request,dealer_id):
# ...

# Create a `get_dealer_details` view to render the dealer details
# def get_dealer_details(request, dealer_id):
# ...

# Create a `add_review` view to submit a review
# def add_review(request):
# ...

def logout_request(request):
    from django.contrib.auth import logout
    username = request.user.username
    logout(request)
    return JsonResponse({
        "userName": username,
        "status": "Logged out"
    })

@csrf_exempt
def registration(request):
    from django.contrib.auth.models import User
    from django.contrib.auth.password_validation import validate_password
    from django.core.exceptions import ValidationError
    from django.db import IntegrityError

    if request.method != "POST":
        return JsonResponse({"status": "Method not allowed"}, status=405)

    try:
        data = json.loads(request.body)
        username = data["userName"]
        password = data["password"]

        user = User(
            username=username,
            first_name=data["firstName"],
            last_name=data["lastName"],
            email=data["email"]
        )

        validate_password(password, user)
        user.set_password(password)
        user.save()

        return JsonResponse({"status": "Registered"})

    except IntegrityError:
        return JsonResponse({"status": "User already exists"}, status=400)
    except (ValidationError, KeyError, ValueError):
        return JsonResponse({"status": "Invalid registration data"}, status=400)

def get_cars(request):
    from .models import CarMake, CarModel

    makes = [
        {"CarMake": make.name}
        for make in CarMake.objects.all()
    ]

    cars = [
        {
            "CarMake": car.car_make.name,
            "CarModel": car.name,
            "CarType": car.type,
            "CarYear": car.year
        }
        for car in CarModel.objects.select_related("car_make").all()
    ]

    return JsonResponse({
        "status": 200,
        "CarMakes": makes,
        "CarModels": cars
    })

from .restapis import get_request


def get_dealerships(request, state="All"):
    try:
        endpoint = "fetchDealers"

        if state != "All":
            endpoint += "/" + state

        dealers = get_request(endpoint)

        return JsonResponse({
            "status": 200,
            "dealers": dealers
        })
    except Exception:
        logger.exception("Failed to fetch dealerships")
        return JsonResponse({"status": 502}, status=502)


def get_dealer_details(request, dealer_id):
    try:
        dealer = get_request(f"fetchDealer/{dealer_id}")

        return JsonResponse({
            "status": 200,
            "dealer": dealer
        })
    except Exception:
        logger.exception("Failed to fetch dealer details")
        return JsonResponse({"status": 502}, status=502)

from .restapis import analyze_review_sentiments, post_review
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import ensure_csrf_cookie


def get_dealer_reviews(request, dealer_id):
    try:
        reviews = get_request(f"fetchReviews/dealer/{dealer_id}")

        for review in reviews:
            result = analyze_review_sentiments(review["review"])
            review["sentiment"] = result["sentiment"]

        return JsonResponse({
            "status": 200,
            "reviews": reviews
        })

    except Exception:
        logger.exception("Failed to fetch reviews")
        return JsonResponse({"status": 502}, status=502)


@require_POST
def add_review(request):
    if not request.user.is_authenticated:
        return JsonResponse({"status": 401}, status=401)

    try:
        data = json.loads(request.body)
        data["name"] = (
            request.user.get_full_name()
            or request.user.username
        )

        review = post_review(data)

        return JsonResponse({
            "status": 200,
            "review": review
        })

    except Exception:
        logger.exception("Failed to add review")
        return JsonResponse({"status": 502}, status=502)


get_dealer_details = ensure_csrf_cookie(get_dealer_details)
