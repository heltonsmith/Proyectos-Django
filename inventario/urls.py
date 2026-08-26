from django.urls import path
from .views import *

urlpatterns = [
    path('saludo/', fun_saludo, name='saludo'),
    path('', fun_home, name='home'),
    path('itemss/', fun_items, name='items'),
]
