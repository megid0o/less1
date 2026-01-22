from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('create/', views.task_create, name='task_create'),
    path('<int:task_id>/', views.task_detail, name='task_detail'),
    path('<int:task_id>/edit/', views.task_update, name='task_update'),
    path('<int:task_id>/delete/', views.task_delete, name='task_delete'),
    path('<int:task_id>/complete/', views.task_complete, name='task_complete'),
    path('<int:task_id>/archive/', views.task_archive, name='task_archive'),
    path('<int:task_id>/restore/', views.task_restore, name='task_restore'),
    path('status/<str:status>/', views.tasks_by_status, name='tasks_by_status'),
    path('priority/<int:priority>/', views.tasks_by_priority, name='tasks_by_priority'),
    path('search/', views.task_search, name='task_search'),
    path('api/tasks/', views.api_task_list, name='api_task_list'),
    path('api/tasks/<int:task_id>/', views.api_task_detail, name='api_task_detail'),
    path('stats/', views.task_statistics, name='task_statistics'),
]