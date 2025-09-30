
from django.urls import path
from . import views

urlpatterns = [
    # Customer-facing
    path('', views.menu, name='menu'),
    path('add-to-cart/<int:pk>/', views.add_to_cart, name='add-to-cart'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),

    # Admin CRUD pages (optional frontend)
    path('items/', views.item_list, name='item-list'),
    path('items/add/', views.item_create, name='item-create'),
    path('items/<int:pk>/edit/', views.item_edit, name='item-edit'),
    path('items/<int:pk>/delete/', views.item_delete, name='item-delete'),
    path('order-success/', views.order_success, name='order_success'),
    path('checkout/', views.checkout, name='checkout')


]
