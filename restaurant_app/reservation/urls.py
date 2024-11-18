from django.urls import path
from .views import mainView, addTable, addReservation, editReservation, deleteReservation

urlpatterns = [
path('', mainView, name='mainView'),
path('addTable/', addTable, name='addTable'),
path('addReservation/', addReservation, name='addReservation'),
path('editReservation/<int:id>/', editReservation, name='editReservation'),
path('deleteReservation/<int:id>/', deleteReservation, name='deleteReservation'),
]