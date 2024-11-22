from django import forms
from .models import Ingredient, Ingredient_category, Ingredient_MeasuringMethod
import datetime

class IngredientForm(forms.ModelForm):

    # category_name = forms.CharField(max_length=100, required=False, label="Category Name")

    class Meta:
        model = Ingredient
        fields = ['name', 'stock', 'measuringMethod', 'category', 'minAmount']

    # def save(self, commit=True):
    #     # Getting the category name from the form
    #     category_name = self.cleaned_data.get('category_name')

    #     # Getting the category if it exists, otherwise create a new one
    #     category, created = Ingredient_category.objects.get_or_create(name=category_name)

    #     # Creating the Ingredient instance and associating it with the category
    #     ingredient = super().save(commit=False)
    #     ingredient.category = category

    #     if commit:
    #         ingredient.save()
    #     return ingredient