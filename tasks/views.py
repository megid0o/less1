from django.shortcuts import render
from django.http import HttpResponse

def task_list(request):
    return HttpResponse("Список задач")

def task_create(request):
    return HttpResponse("Создание задачи")

def task_detail(request, task_id):
    return HttpResponse(f"Детали задачи {task_id}")

def task_edit(request, task_id):
    return HttpResponse(f"Редактирование задачи {task_id}")

def task_delete(request, task_id):
    return HttpResponse(f"Удаление задачи {task_id}")

def tasks_by_status(request, status):
    return HttpResponse(f"Задачи со статусом: {status}")

def tasks_by_priority(request, priority):
    return HttpResponse(f"Задачи с приоритетом: {priority}")

def tasks_by_due_date(request, due_date):
    return HttpResponse(f"Задачи до даты: {due_date}")

def task_complete(request, task_id):
    return HttpResponse(f"Завершение задачи {task_id}")

def task_archive(request, task_id):
    return HttpResponse(f"Архивация задачи {task_id}")

def task_restore(request, task_id):
    return HttpResponse(f"Восстановление задачи {task_id}")

def change_priority(request, task_id, new_priority):
    return HttpResponse(f"Изменение приоритета задачи {task_id} на {new_priority}")

def task_search(request):
    return HttpResponse("Поиск задач")

def task_search_results(request, query):
    return HttpResponse(f"Результаты поиска: {query}")

def task_statistics(request):
    return HttpResponse("Статистика задач")

def task_statistics_year(request, year):
    return HttpResponse(f"Статистика за {year} год")

def task_statistics_month(request, year, month):
    return HttpResponse(f"Статистика за {month}.{year}")

def api_task_list(request):
    return HttpResponse("API: Список задач")

def api_task_detail(request, task_id):
    return HttpResponse(f"API: Детали задачи {task_id}")

def export_tasks(request):
    return HttpResponse("Экспорт задач")

def import_tasks(request):
    return HttpResponse("Импорт задач")

def category_list(request):
    return HttpResponse("Список категорий")

def category_detail(request, category_id):
    return HttpResponse(f"Детали категории {category_id}")

def tag_list(request):
    return HttpResponse("Список тегов")

def tasks_by_tag(request, tag_name):
    return HttpResponse(f"Задачи с тегом: {tag_name}")