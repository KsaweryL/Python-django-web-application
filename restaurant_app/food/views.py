from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Ingredient
from .forms import IngredientForm

# Create your views here.

def view_food_test(request):
    return HttpResponse("Test")

# @login_required
def view_ingredients(request):
    ingredients = Ingredient.objects.all()
    context = {'ingredients': ingredients}
    return render(request, 'food/ingredients/index.html', context)

def add_ingredient(request):
    if request.method == 'POST':
        ingredients = IngredientForm(request.POST)

        if ingredients.is_valid():
            ingredients = ingredients.save(commit=False)
            ingredients.save()
            return redirect('view_ingredients')
        else:
            context = {'form': ingredients}
            return render(request, 'food/ingredients/add.html', context)

    else:
        ingredients = IngredientForm()
        context = {'form': ingredients}
        return render(request, 'food/ingredients/add.html', context)