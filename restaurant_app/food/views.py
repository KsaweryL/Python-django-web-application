from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Ingredient, Meal, Meal_ingredient, Meal_category, Table, Order, Order_meal
from home.models import Message
from .forms import IngredientForm, MealForm, MealCategoryForm, MealIngredientForm, IngredientCategoryForm, PlaceOrderForm
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
import json
# Create your views here.
@login_required(login_url="/login")

def view_food_test(request):
    return HttpResponse("Test")

def render_ingredients_table(request):
    if not request.user.is_superuser:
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
    if not request.user.is_superuser:
        return redirect('/reservation')
    message = Message.objects.filter(has_been_read=False).first()
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'add-new-ingredient':
            return redirect('add_ingredient')
        elif action == 'mark_as_read' and message:
            message.has_been_read = True
            message.save()
            return redirect('view_ingredients')
        else:
            return render_ingredients_table(request)
    else:
        ingredients = Ingredient.objects.all()
        context = {
            'ingredients': ingredients,
            'message': message, 
        }
        return render(request, 'food/ingredients/main_view_ingredients.html', context)

# def view_ingredients(request):
#     if not request.user.is_superuser:
#         return redirect('/reservation')
#     if request.method == 'POST':
#         action = request.POST.get('action')
#         if action == 'add-new-ingredient':
#                 return redirect('add_ingredient')
#         else:
#             return render_ingredients_table(request)
#     else:
#         return render_ingredients_table(request)
    
def add_ingredient(request):
    if not request.user.is_superuser:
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
    if not request.user.is_superuser:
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
    if not request.user.is_superuser:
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
    if not request.user.is_superuser:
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
    if not request.user.is_superuser:
        return redirect('/reservation')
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
    if not request.user.is_superuser:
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
    if not request.user.is_superuser:
        return redirect('/reservation')
    meal = get_object_or_404(Meal, id = id)
    meal.delete()
    return redirect('menu')


def editMeal(request, id):
    if not request.user.is_superuser:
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
    if not request.user.is_superuser:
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
    if not request.user.is_superuser:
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
    if not request.user.is_superuser:
        return redirect('/reservation')
    mealIngredient = get_object_or_404(Meal_ingredient, id = id)
    mealIngredient.delete()
    return redirect('menu')


def addMealCategory(request):
    if not request.user.is_superuser:
        return redirect('/reservation')
    if request.method == 'POST':
        form = MealCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('menu')
    else:
        form = MealCategoryForm()
    return render(request, 'food/meals/addMealCategory.html', {'form': form})



#===========================================================
@login_required(login_url="/login")

def place_order(request):
    categories = Meal_category.objects.all()
    meals = Meal.objects.all()
    tables = Table.objects.all()

    if request.method == 'POST':
        print("POST request received")
        # Handle form submission
        table_id = request.POST.get('table')
        category_ids = request.POST.getlist('category[]')
        meal_ids = request.POST.getlist('meal[]')
        amounts = request.POST.getlist('amount[]')

        # Check if all the necessary data is received
        print(f"Table ID: {table_id}")
        print(f"Category IDs: {category_ids}")
        print(f"Meal IDs: {meal_ids}")
        print(f"Amounts: {amounts}")

        if table_id and category_ids and meal_ids and amounts:
            try:
                # Create Order instance with the correct Table object
                table = Table.objects.get(id=table_id)
                order = Order(reservation=table, date=timezone.now())
                order.save()

                order_id = order.id

                # Create Order_meal instances based on submitted data
                for category_id, meal_id, amount in zip(category_ids, meal_ids, amounts):
                    meal = Meal.objects.get(id=meal_id)
                    Order_meal.objects.create(
                        order=order,
                        meal=meal,
                        amount=amount
                    )
                    meal_ingredients = Meal_ingredient.objects.filter(meal=meal)
                    for meal_ingredient in meal_ingredients:
                        ingredient = meal_ingredient.ingredient
                        if ingredient.stock - meal_ingredient.amount*int(amount) < 0:
                            order = Order.objects.get(id = order_id)
                            order.delete()
                            print("Ingredient problem.")
                            return render(request, 'food/orders/place_order.html', {
                                'categories': categories,
                                'meals': meals,
                                'tables': tables,
                                'error': "Not enough of: " + ingredient.name + ", for: " + meal.name,
                            })
                        ingredient.stock = ingredient.stock - meal_ingredient.amount*int(amount)
                        if ingredient.stock <= ingredient.minAmount:
                            message = Message(message="Low level of:" + ingredient.name, has_been_read=False)
                            message.save()
                        # Ksawery Jonasz
                        ingredient.save()


                print(f"Order ID {order.id} created successfully!")
                
                # Redirect to order success page or order summary
                return redirect('order_success', order_id=order.id)
            except Table.DoesNotExist:
                print(f"Table with ID {table_id} does not exist.")
                # Handle the error gracefully here
                return render(request, 'food/orders/place_order.html', {
                    'categories': categories,
                    'meals': meals,
                    'tables': tables,
                    'error': "Selected table not found.",
                })
        else:
            print("Form data incomplete. Check the form.")
            return render(request, 'food/orders/place_order.html', {
                'categories': categories,
                'meals': meals,
                'tables': tables,
                'error': "Form data is incomplete.",
            })
    else:
        # If it's a GET request, render the order page
        return render(request, 'food/orders/place_order.html', {
            'categories': categories,
            'meals': meals,
            'tables': tables,
        })


def order_success(request, order_id):
    order = Order.objects.get(id=order_id)
    order_meals = Order_meal.objects.filter(order=order)
    return render(request, 'food/orders/order_success.html', {'order': order, 'order_meals': order_meals})

@csrf_exempt
def mark_as_read(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        message_id = data.get('id')

        try:
            message = Message.objects.get(id=message_id)
            message.has_been_read = True
            message.save()
            return JsonResponse({'success': True})
        except Message.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Message not found'}, status=404)