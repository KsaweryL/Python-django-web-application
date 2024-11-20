from django.db import models
from reservation.models import Table

# Different categories of meals
class Meal_category(models.Model):
    name = models.CharField(max_length=100)

# Ingredients that can be used in meals.
class Ingredient(models.Model):
    name = models.CharField(max_length=100)
    stock = models.IntegerField()

# Meal offered in the restaurant.
class Meal(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Meal_category, on_delete=models.SET_DEFAULT, default=1)
    ingredients = models.ManyToManyField(Ingredient)  # Simplified way to associate ingredients

# Customer order linked to a specific reservation (which is tied to a table).
class Order(models.Model):
    date = models.DateField()
    reservation = models.ForeignKey(Table, on_delete=models.CASCADE)

# Table that links orders to specific meals ordered by the customer.
# Allows an order to consist of multiple meals
class Order_meal(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)
