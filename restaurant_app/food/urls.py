from django.urls import path
from .views import view_food_test, view_ingredients, add_ingredient, get_ingredient, edit_ingredient

urlpatterns = [
    path('ingredients/', view_ingredients, name='view_ingredients'),
    path('ingredients/add/', add_ingredient, name='add_ingredient'),
    path('ingredients/<int:id>/', get_ingredient, name='get_ingredient'),
    path('ingredients/edit-ingredient/<int:id>/', edit_ingredient, name='edit_ingredient'),
]