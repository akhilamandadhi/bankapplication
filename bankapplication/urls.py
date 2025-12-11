from django.contrib import admin
from django.urls import path
from bankapp import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('base/', views.base, name='base'), 
    path('new_account/', views.new_account, name='new_account'),
    path('deposit/', views.deposit, name='deposit'),
    path('withdraw/', views.withdraw, name='withdraw'),
    path('balance/', views.balance, name='balance'),
    path('transfer/', views.transfer, name='transfer'),
    path('close_account/', views.close_account, name='close_account'),
    path('about_us/', views.about_us, name='about_us'),
]
