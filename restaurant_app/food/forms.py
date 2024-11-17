from django import forms
from .models import Ingredient
import datetime

class IngredientForm(forms.ModelForm):
    class Meta:
        model = Ingredient
        fields = ['name', 'stock']