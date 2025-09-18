# Bookingapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),          # root of the app
    path('index/', views.index, name='index'),
    path('booking/', views.booking, name='booking'),
    path('display/<int:booking_id>/', views.display_booking, name='display_booking'),
    path('update/<int:booking_id>/', views.update_booking, name='update_booking'),
    path('delete/<int:booking_id>/', views.delete_booking, name='delete_booking'),
    path('guests/', views.guests_list, name='guests_list'),
]
