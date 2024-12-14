from django.shortcuts import render
from django.contrib.auth import authenticate
from django.contrib import messages
#from .models import FoodMealCategory, FoodMeal

def index(request):
    return render(request, 'index.html')

def menu(request):
#    categories = FoodMealCategory.objects.prefetch_related('meals')
    return render(request, 'menu.html')#, {'categories': categories})
"""
def menu_category(request, category_id):
    if request.method == "GET":
        meals = FoodMeal.objects.filter(category_id=category_id).values('name', 'description', 'price')
        return JsonResponse(list(meals), safe=False)
"""
def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            #login(request, user)
            messages.success(request, 'Logged in successfully!')
            #return redirect('index')  # Redirect to the home app's index
        else:
            messages.error(request,'Invalid username or password')
    return render(request, 'login.html')
