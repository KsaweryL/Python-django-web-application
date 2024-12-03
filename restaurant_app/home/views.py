from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, logout, login as auth_login
from django.contrib import messages
from reservation.views import mainView
from food.models import Meal, Meal_category

def index(request):
    return render(request, 'index.html')

def menu(request):
    categories = Meal_category.objects.prefetch_related('meal_set')
    return render(request, 'menu.html', {'categories': categories})
"""
def menu_category(request, category_id):
    if request.method == "GET":
        meals = FoodMeal.objects.filter(category_id=category_id).values('name', 'description', 'price')
        return JsonResponse(list(meals), safe=False)
"""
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
if request.user.username != 'Admin':
        messages.error(request, "You do not have permission to view this page.")
        return redirect('/')
"""
