from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Ingredient, Meal, Meal_ingredient, Meal_category
from .forms import IngredientForm, MealForm, MealCategoryForm, MealIngredientForm, IngredientCategoryForm

# Create your views here.
@login_required(login_url="/login")

def view_food_test(request):
    return HttpResponse("Test")

def render_ingredients_table(request):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    ingredients = Ingredient.objects.all()

    # Filtering by category if a query parameter is provided
    category_filter = request.GET.get('category')
    if category_filter:
        ingredients = ingredients.filter(category__name__icontains=category_filter)

    # Filtering by name if a query parameter is provided
    name_filter = request.GET.get('name')
    if name_filter:
        ingredients = ingredients.filter(name__icontains=name_filter)
    
    context = {'ingredients': ingredients}
    return render(request, 'food/ingredients/main_view_ingredients.html', context)


def view_ingredients(request):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'add-new-ingredient':
                return redirect('add_ingredient')
        else:
            return render_ingredients_table(request)
    else:
        return render_ingredients_table(request)


def add_ingredient(request):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'goBack':
            return redirect('view_ingredients')
        else:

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
    if request.user.username != 'Admin':
        return redirect('/reservation')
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
    if request.user.username != 'Admin':
        return redirect('/reservation')
    ingredient = get_object_or_404(Ingredient, id=id)

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'save':
            form = IngredientForm(request.POST, instance=ingredient)
            if form.is_valid():
                form.save()  # Save the edited news
                return redirect('view_ingredients')  # Redirect to the news detail page
        elif action == 'delete':
            # Perform the delete action
            ingredient.delete()
            return redirect('view_ingredients')
        elif action == 'goBack':
            return redirect('view_ingredients')

    else:
        form = IngredientForm(instance=ingredient)
    
    return render(request, 'food/ingredients/edit_ingredient.html', {'form': form})

def add_ingredient_category(request):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    if request.method == 'POST':
        form = IngredientCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_ingredients')
    else:
        form = IngredientCategoryForm()
    return render(request, 'food/ingredients/add_ingredient_category.html', {'form': form})

@login_required(login_url="/login")
def menu(request):
    meals = Meal.objects.all()
    mealIngredients = Meal_ingredient.objects.all()
    categories = Meal_category.objects.all()

    category_filter = request.GET.get('category')

    if category_filter:
        if category_filter is not "None":
            meals = meals.filter(category__id=category_filter)

    print(category_filter)
    context = {'meals': meals, 'mealIngredients': mealIngredients, 'mealCategories': categories}
    return render(request, 'food/meals/menu.html', context)


def addMeal(request):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    if request.method == 'POST':
        form = MealForm(request.POST)
        if form.is_valid():
            meal = form.save()
            meal_id = meal.id
            mealIngredients = Meal_ingredient.objects.filter(meal=meal)
            context = {'form': form, 'mealIngredients': mealIngredients, 'id': meal_id}
            return render(request, 'food/meals/editMeal.html', context)
    else:
        form = MealForm()
    return render(request, 'food/meals/addMeal.html', {'form': form})


def deleteMeal(request, id):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    meal = get_object_or_404(Meal, id = id)
    meal.delete()
    return redirect('menu')


def editMeal(request, id):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    meal = get_object_or_404(Meal, id=id)
    if request.method == 'POST':
        form = MealForm(request.POST, instance=meal)
        if form.is_valid():
            form.save()
            return redirect('menu')
    else:
        form = MealForm(instance=meal)
    mealIngredients = Meal_ingredient.objects.filter(meal=meal)
    context = {'form': form, 'mealIngredients': mealIngredients, 'id': id}
    return render(request, 'food/meals/editMeal.html', context)



def addMealIngredient(request, id):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    if request.method == 'POST':
        form = MealIngredientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('menu')
    else:
        meal = get_object_or_404(Meal, id=id)
        form = MealIngredientForm(initial={'meal': meal})
    return render(request, 'food/meals/addMealIngredient.html', {'form': form, 'id': id})


def editMealIngredient(request, id):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    mealIngredient = get_object_or_404(Meal_ingredient, id=id)
    if request.method == 'POST':
        form = MealIngredientForm(request.POST, instance=mealIngredient)
        if form.is_valid():
            form.save()
            return redirect('menu')
    else:
        form = MealIngredientForm(instance=mealIngredient)
    context = {'form': form, 'id': id}
    return render(request, 'food/meals/editMealIngredient.html', context)


def deleteMealIngredient(request, id):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    mealIngredient = get_object_or_404(Meal_ingredient, id = id)
    mealIngredient.delete()
    return redirect('menu')


def addMealCategory(request):
    if request.user.username != 'Admin':
        return redirect('/reservation')
    if request.method == 'POST':
        form = MealCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('menu')
    else:
        form = MealCategoryForm()
    return render(request, 'food/meals/addMealCategory.html', {'form': form})