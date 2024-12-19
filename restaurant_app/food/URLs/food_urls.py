from django.urls import path
from . import views

app_name = 'food'

urlpatterns = [
    path('place_order/<int:reservation_id>/', views.place_order_view, name='place_order'),
    path('order_confirmation/<int:order_id>/', views.order_confirmation_view, name='order_confirmation'),
    path('view_all_orders/', views.view_all_orders, name='view_all_orders'),  
]