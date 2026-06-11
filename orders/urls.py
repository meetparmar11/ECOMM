from django.urls import path
from . import views

urlpatterns = [
    path('', views.order_list, name='orders'),
    path('checkout/', views.checkout, name='checkout'),
    path('accept/<int:order_id>/', views.accept_order, name='accept-order'),
]
