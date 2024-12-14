from django.db import models
from reservation.models import Table

# Different categories of meals
class Meal_category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Ingredient_MeasuringMethod(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name  # Display the name field in dropdowns

class Meal(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=300, null = True)
    category = models.ForeignKey(Meal_category, on_delete=models.SET_DEFAULT, default = 1)
    price = models.DecimalField(max_digits=5, decimal_places=2, default=10)
    
    def __str__(self):
        return self.name

class Ingredient_category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name  # Display the name field in dropdowns

class Ingredient(models.Model):
    name = models.CharField(max_length=100)
    stock = models.DecimalField(max_digits=5, decimal_places=2, default=1)
    measuringMethod = models.ForeignKey(
        Ingredient_MeasuringMethod, 
        on_delete=models.SET_DEFAULT,
        # on_delete=models.SET_NULL, 
        default = 1
        # null=True, 
        # blank=True
    )
    category = models.ForeignKey(Ingredient_category, on_delete=models.SET_DEFAULT, default = 1)
    minAmount = models.DecimalField(max_digits=5, decimal_places=2, default=1)

    def __str__(self):
        return self.name

class Meal_ingredient(models.Model):
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.SET_NULL, null=True)
    amount = models.DecimalField(max_digits=5, decimal_places=2, default=1)

class Order(models.Model):
    date = models.DateField()
    reservation = models.ForeignKey(Table, on_delete=models.CASCADE)

# Table that links orders to specific meals ordered by the customer.
# Allows an order to consist of multiple meals
class Order_meal(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)
    amount = models.IntegerField(default=1)  # Make sure this field exists for the amount

