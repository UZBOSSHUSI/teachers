from django.contrib import admin
from django.urls import path
from main.views import home, register_view, login_view, logout_view, teachers

urlpatterns = [

    path('', home, name='home'),
    path('teachers/', teachers, name='teachers'),

    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
]