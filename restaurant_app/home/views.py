from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, logout, login as auth_login
from django.contrib import messages
from reservation.views import mainView
from food.models import Meal, Meal_category, Ingredient, Meal_ingredient

def index(request):

    user_authenticated = False
    if request.user.is_authenticated:
        user_authenticated = True

    return render(request, 'index.html', {'user_authenticated': user_authenticated})

def menu(request):

    categories = Meal_category.objects.prefetch_related('meal_set')

    user_authenticated = False
    if request.user.is_authenticated:
        user_authenticated = True

    #this directory is responsible for determining whether meal should be set as "accessible" 
    # for customers in the main menu
    not_accessible_meals_dir = {}
    meals = Meal.objects.all()
    ingredients = Ingredient.objects.all()
    meal_ingredients = Meal_ingredient.objects.all()

    for meal_ingredient in meal_ingredients:
        for ingredient in ingredients:
            if ingredient == meal_ingredient.ingredient and ingredient.stock < meal_ingredient.amount:
                not_accessible_meals_dir[meal_ingredient.meal] = True

    return render(request, 'menu.html', {'categories': categories, 'not_accessible_meals_dir': not_accessible_meals_dir, 'user_authenticated': user_authenticated})

def loginfun(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            #messages.success(request, 'Logged in successfully!')
            return redirect(mainView)
        else:
            messages.error(request,'Invalid username or password')
    return render(request, 'login.html')

def logoutfun(request):
    logout(request)
    return render(request, 'index.html')

    """
condition to see only by manager (this into beginning of the desired function)
    if not request.user.is_superuser:
        messages.error(request, "You do not have permission to view this page.")
        return redirect('/')
"""
