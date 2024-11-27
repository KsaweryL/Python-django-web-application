from django import forms
from .models import Ingredient, Ingredient_category, Ingredient_MeasuringMethod, Meal, Meal_category, Meal_ingredient
import datetime

class IngredientForm(forms.ModelForm):

    class Meta:
        model = Ingredient
        fields = ['name', 'stock', 'measuringMethod', 'category', 'minAmount']

class IngredientCategoryForm(forms.ModelForm):
    class Meta:
        model = Ingredient_category
        fields = ['name']

class MealForm(forms.ModelForm):
    class Meta:
        model = Meal
        fields = ['name', 'description', 'category', 'price']


class MealCategoryForm(forms.ModelForm):
    class Meta:
        model = Meal_category
        fields = ['name']


class MealIngredientForm(forms.ModelForm):
    class Meta:
        model = Meal_ingredient
        fields = ['meal', 'ingredient', 'amount'] 
