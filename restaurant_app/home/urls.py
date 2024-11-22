from django.urls import path
from .views import index, menu, login

urlpatterns = [
    path('', index, name='index'),
    path('menu', menu, name='menu'),
    path('login', login, name='login'),
]