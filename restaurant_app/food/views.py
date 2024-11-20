from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.utils import timezone
from .models import Order, Meal, Order_meal, Table

# View to display the form and handle placing an order
def place_order_view(request, reservation_id):
    if request.method == "POST":
        meal_ids = request.POST.getlist('meal_ids')
        
        order = place_order(reservation_id, meal_ids)
        
        return redirect('order_confirmation', order_id=order.id)
    
    # GET requests renders the form with available meals
    meals = Meal.objects.all()  
    return render(request, 'place_order.html', {'meals': meals, 'reservation_id': reservation_id})

# Function to create an order and associate it with meals
def place_order(reservation_id, meal_ids):
    reservation = Table.objects.get(id=reservation_id)
    
    order = Order.objects.create(
        date=timezone.now().date(),
        reservation=reservation
    )
    
    # Link meals to the order using the Order_meal table
    for meal_id in meal_ids:
        meal = Meal.objects.get(id=meal_id)
        Order_meal.objects.create(order=order, meal=meal)
    
    return order

# View to display order confirmation after the order is placed
def order_confirmation_view(request, order_id):
    order = Order.objects.get(id=order_id)
    meals_in_order = Order_meal.objects.filter(order=order)
    return render(request, 'order_confirmation.html', {'order': order, 'meals': meals_in_order})
