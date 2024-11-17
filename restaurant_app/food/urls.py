from django.urls import path
from .views import view_food_test, view_ingredients, add_ingredient

urlpatterns = [
    path('ingredients/', view_ingredients, name='view_ingredients'),
    path('ingredients/add/', add_ingredient, name='add_ingredient'),
]