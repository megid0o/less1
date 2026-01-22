from django.urls import path
from . import views

urlpatterns = [
    path('', views.TaskListView.as_view(), name='task_list'),
    path('create/', views.TaskCreateView.as_view(), name='task_create'),
    path('<int:pk>/', views.TaskDetailView.as_view(), name='task_detail'),
    path('<int:pk>/edit/', views.TaskUpdateView.as_view(), name='task_update'),
    path('<int:pk>/delete/', views.TaskDeleteView.as_view(), name='task_delete'),
    
    path('<int:task_id>/complete/', views.TaskCompleteView.as_view(), name='task_complete'),
    path('<int:task_id>/archive/', views.TaskArchiveView.as_view(), name='task_archive'),
    path('<int:task_id>/restore/', views.TaskRestoreView.as_view(), name='task_restore'),
    
    path('status/<str:status>/', views.TasksByStatusView.as_view(), name='tasks_by_status'),
    path('priority/<int:priority>/', views.TasksByPriorityView.as_view(), name='tasks_by_priority'),
    path('search/', views.TaskSearchView.as_view(), name='task_search'),
    
    path('api/tasks/', views.ApiTaskListView.as_view(), name='api_task_list'),
    path('api/tasks/<int:task_id>/', views.ApiTaskDetailView.as_view(), name='api_task_detail'),
    
    path('stats/', views.TaskStatisticsView.as_view(), name='task_statistics'),
    path('dashboard/', views.TaskDashboardView.as_view(), name='task_dashboard'),
    
    path('export/', views.TaskExportView.as_view(), name='task_export'),
    path('import/', views.TaskImportView.as_view(), name='task_import'),
    
    path('bulk-delete/', views.TaskBulkDeleteView.as_view(), name='task_bulk_delete'),
]