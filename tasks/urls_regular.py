from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('create/', views.task_create, name='task_create'),
    path('<int:task_id>/', views.task_detail, name='task_detail'),
    path('<int:task_id>/edit/', views.task_edit, name='task_edit'),
    path('<int:task_id>/delete/', views.task_delete, name='task_delete'),

    path('status/new/', views.tasks_by_status, {'status': 'new'}, name='tasks_new'),
    path('status/in_progress/', views.tasks_by_status, {'status': 'in_progress'}, name='tasks_in_progress'),
    path('status/completed/', views.tasks_by_status, {'status': 'completed'}, name='tasks_completed'),
    path('status/archived/', views.tasks_by_status, {'status': 'archived'}, name='tasks_archived'),
    
    path('priority/<int:priority>/', views.tasks_by_priority, name='tasks_by_priority'),
    path('due/<str:due_date>/', views.tasks_by_due_date, name='tasks_by_due_date'),
    
    path('<int:task_id>/complete/', views.task_complete, name='task_complete'),
    path('<int:task_id>/archive/', views.task_archive, name='task_archive'),
    path('<int:task_id>/restore/', views.task_restore, name='task_restore'),
    path('<int:task_id>/change-priority/<int:new_priority>/', views.change_priority, name='change_priority'),
    
    path('search/', views.task_search, name='task_search'),
    path('search/<str:query>/', views.task_search_results, name='task_search_results'),
    
    path('stats/', views.task_statistics, name='task_statistics'),
    path('stats/<int:year>/', views.task_statistics_year, name='task_statistics_year'),
    path('stats/<int:year>/<int:month>/', views.task_statistics_month, name='task_statistics_month'),
    
    path('api/tasks/', views.api_task_list, name='api_task_list'),
    path('api/tasks/<int:task_id>/', views.api_task_detail, name='api_task_detail'),
    
    path('export/', views.export_tasks, name='export_tasks'),
    path('import/', views.import_tasks, name='import_tasks'),
    
    path('categories/', views.category_list, name='category_list'),
    path('categories/<int:category_id>/', views.category_detail, name='category_detail'),
    path('tags/', views.tag_list, name='tag_list'),
    path('tags/<str:tag_name>/', views.tasks_by_tag, name='tasks_by_tag'),
]