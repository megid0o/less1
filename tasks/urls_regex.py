from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('create/', views.task_create, name='task_create'),
    re_path(r'^(?P<task_id>\d+)/$', views.task_detail, name='task_detail'),
    re_path(r'^(?P<task_id>\d+)/edit/$', views.task_edit, name='task_edit'),
    re_path(r'^(?P<task_id>\d+)/delete/$', views.task_delete, name='task_delete'),
    
    re_path(r'^status/(?P<status>new|in_progress|completed|archived)/$', views.tasks_by_status, name='tasks_by_status'),
    
    re_path(r'^priority/(?P<priority>[1-5])/$', views.tasks_by_priority, name='tasks_by_priority'),
    re_path(r'^due/(?P<due_date>\d{4}-\d{2}-\d{2})/$', views.tasks_by_due_date, name='tasks_by_due_date'),
    
    re_path(r'^(?P<task_id>\d+)/complete/$', views.task_complete, name='task_complete'),
    re_path(r'^(?P<task_id>\d+)/archive/$', views.task_archive, name='task_archive'),
    re_path(r'^(?P<task_id>\d+)/restore/$', views.task_restore, name='task_restore'),
    re_path(r'^(?P<task_id>\d+)/change-priority/(?P<new_priority>\d+)/$', views.change_priority, name='change_priority'),
    
    path('search/', views.task_search, name='task_search'),
    path('search/<str:query>/', views.task_search_results, name='task_search_results'),
    
    re_path(r'^stats/$', views.task_statistics, name='task_statistics'),
    re_path(r'^stats/(?P<year>\d{4})/$', views.task_statistics_year, name='task_statistics_year'),
    re_path(r'^stats/(?P<year>\d{4})/(?P<month>\d{1,2})/$', views.task_statistics_month, name='task_statistics_month'),
    
    path('api/tasks/', views.api_task_list, name='api_task_list'),
    path('api/tasks/<int:task_id>/', views.api_task_detail, name='api_task_detail'),
    
    path('export/', views.export_tasks, name='export_tasks'),
    path('import/', views.import_tasks, name='import_tasks'),
    
    path('categories/', views.category_list, name='category_list'),
    re_path(r'^categories/(?P<category_id>\d+)/$', views.category_detail, name='category_detail'),
    path('tags/', views.tag_list, name='tag_list'),
    re_path(r'^tags/(?P<tag_name>[a-zA-Z0-9_-]+)/$', views.tasks_by_tag, name='tasks_by_tag'),
]