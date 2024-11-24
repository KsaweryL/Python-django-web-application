from django.urls import path
from .views import index, menu, login#, menu_category

urlpatterns = [
    path('', index, name='index'),
    path('menu', menu, name='menu'),
    #path('menu/category/<int:category_id>/', menu_category, name='menu_category'),
    path('login', login, name='login'),
]