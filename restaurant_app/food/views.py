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

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'add-new-ingredient':
                return redirect('add_ingredient')
        else:
            ingredients = Ingredient.objects.all()
            context = {'ingredients': ingredients}
            return render(request, 'food/ingredients/index.html', context)
    else:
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
    
def get_ingredient(request, id):
    ingredient = get_object_or_404(Ingredient, id=id)

    context = {'ingredient': ingredient}

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'edit':
            return redirect('edit_ingredient',id=id)
        elif action == 'delete':
            # Perform the delete action
            ingredient.delete()
            return redirect('view_ingredients')
        
    return render(request, 'food/ingredients/view_ingredient.html', context)

def edit_ingredient(request, id):
    ingredient = get_object_or_404(Ingredient, id=id)

    if request.method == 'POST':
        form = IngredientForm(request.POST, instance=ingredient)
        if form.is_valid():
            form.save()  # Save the edited news
            return redirect('view_ingredients')  # Redirect to the news detail page
        
    else:
        form = IngredientForm(instance=ingredient)
    
    return render(request, 'food/ingredients/edit_ingredient.html', {'form': form})