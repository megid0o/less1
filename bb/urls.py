from django.urls import path
from . import views

urlpatterns = [
    path('', views.bb_list, name='bb_list'),
]