from django.urls import path
from .views import mainView, addTable, addReservation, editReservation, deleteReservation, editTable, deleteTable

urlpatterns = [
path('', mainView, name='mainView'),
path('addTable/', addTable, name='addTable'),
path('addReservation/<int:id>/', addReservation, name='addReservation'),
path('editReservation/<int:id>/', editReservation, name='editReservation'),
path('deleteReservation/<int:id>/', deleteReservation, name='deleteReservation'),
path('editTable/<int:id>/', editTable, name='editTable'),
path('deleteTable/<int:id>/', deleteTable, name='deleteTable'),
]