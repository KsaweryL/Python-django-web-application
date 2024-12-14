from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Role(models.Model):
    name = models.CharField(max_length=100)

class User_role(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_DEFAULT, default=1)
    role = models.ForeignKey(Role, on_delete=models.SET_DEFAULT, default=1)
"""
# Menu
class FoodMealCategory(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class FoodMeal(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(FoodMealCategory, on_delete=models.CASCADE, related_name='meals')

    def __str__(self):
        return self.name
"""
