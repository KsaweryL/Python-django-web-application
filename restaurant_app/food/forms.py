from django import forms
from .models import Ingredient, Ingredient_category, Ingredient_MeasuringMethod, Meal, Meal_category, Meal_ingredient,Order,Order_meal,Table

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


# Form to handle placing an order (keeping the name `place_order`)

class PlaceOrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['reservation']  # Include only reservation (table) for now

    reservation = forms.ModelChoiceField(queryset=Table.objects.all(), empty_label="Select a table")

# Form for adding meals to an order (OrderMeal)
class OrderMealForm(forms.ModelForm):
    class Meta:
        model = Order_meal
        fields = ['order', 'meal', 'amount']