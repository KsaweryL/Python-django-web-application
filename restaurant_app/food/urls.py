from django.urls import path
from .views import  view_food_test, view_ingredients, add_ingredient, get_ingredient, edit_ingredient, menu, addMeal, deleteMeal, addMealIngredient, deleteMealIngredient, addMealCategory, editMeal, editMealIngredient, add_ingredient_category,place_order,order_success
from . import views

urlpatterns = [
    path('ingredients/', view_ingredients, name='view_ingredients'),
    path('ingredients/add/', add_ingredient, name='add_ingredient'),
    path('ingredients/<int:id>/', get_ingredient, name='get_ingredient'),
    path('ingredients/edit-ingredient/<int:id>/', edit_ingredient, name='edit_ingredient'),
    path('ingredients/add-ingredient-category/', add_ingredient_category, name='addIngredientCategory'),
    path('menu/', menu, name='menu'),
    path('menu/add-meal/', addMeal, name='addMeal'),
    path('menu/delete-meal/<int:id>/', deleteMeal, name='deleteMeal'),
    path('menu/edit-meal/<int:id>/', editMeal, name='editMeal'),
    path('menu/add-meal-ingredient/<int:id>/', addMealIngredient, name='addMealIngredient'),
    path('menu/delete-meal-ingredient/<int:id>/', deleteMealIngredient, name='deleteMealIngredient'),
    path('menu/edit-meal-ingredient/<int:id>/', editMealIngredient, name='editMealIngredient'),
    path('menu/add-meal-category/', addMealCategory, name='addMealCategory'),
    path('place_order/',place_order, name='place_order'),
    path('order_success/<int:order_id>/', order_success, name='order_success'),
    path('view_all_orders/', views.view_all_orders, name='view_all_orders'),  
    path('cancel_order/<int:order_id>/', views.cancel_order, name='cancel_order'),
]
    
    