from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='icecream_index'),
    path('kiosks/', views.kiosk_list, name='kiosk_list'),
    path('icecreams/', views.icecream_list, name='icecream_list'),
]