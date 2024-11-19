from django.db import models
from reservation.models import Table

# Create your models here.
class Meal_category(models.Model):
    name = models.CharField(max_length=100)


class Meal(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Meal_category, on_delete=models.SET_DEFAULT, default = 1)

class Ingredient_category(models.Model):
    name = models.CharField(max_length=100)

class Ingredient(models.Model):
    name = models.CharField(max_length=100)
    stock = models.IntegerField()
    measuringMethod = models.CharField(max_length=100, default="", null=True, blank=True)
    category = models.ForeignKey(Ingredient_category, on_delete=models.SET_DEFAULT, default = 1)
    minAmount = models.IntegerField(default=0)

class Meal_ingredient(models.Model):
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.SET_NULL, null=True)


class Order(models.Model):
    date = models.DateField()
    reservation = models.ForeignKey(Table, on_delete=models.CASCADE)


class Order_meal(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)