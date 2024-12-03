from django.urls import path
from .views import index, menu, loginfun, logoutfun

app_name = 'home'

urlpatterns = [
    path('', index, name='index'),
    path('menu', menu, name='menu'),
    path('login', loginfun, name='login'),
    path('logout', logoutfun, name='logout'),
]