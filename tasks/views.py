from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from .models import Task
from .forms import TaskForm

def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    return render(request, 'tasks/task_detail.html', {'task': task})

def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save()
            messages.success(request, 'Задача создана успешно')
            return redirect('task_detail', task_id=task.id)
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Создать задачу'})

def task_update(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Задача обновлена')
            return redirect('task_detail', task_id=task.id)
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Редактировать задачу'})

def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Задача удалена')
        return redirect('task_list')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})

def task_complete(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.status = 'done'
    task.is_completed = True
    task.save()
    messages.success(request, 'Задача отмечена как выполненная')
    return redirect('task_list')

def task_archive(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.status = 'archived'
    task.save()
    messages.success(request, 'Задача перемещена в архив')
    return redirect('task_list')

def task_restore(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.status = 'todo'
    task.save()
    messages.success(request, 'Задача восстановлена')
    return redirect('task_list')

def tasks_by_status(request, status):
    tasks = Task.objects.filter(status=status)
    status_display = dict(Task.STATUS_CHOICES).get(status, status)
    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'title': f'Задачи со статусом: {status_display}'
    })

def tasks_by_priority(request, priority):
    tasks = Task.objects.filter(priority=priority)
    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'title': f'Задачи с приоритетом: {priority}'
    })

def task_search(request):
    query = request.GET.get('q', '')
    if query:
        tasks = Task.objects.filter(title__icontains=query) | Task.objects.filter(description__icontains=query)
    else:
        tasks = Task.objects.none()
    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'query': query,
        'title': f'Результаты поиска: {query}'
    })

def api_task_list(request):
    tasks = Task.objects.all()
    data = [
        {
            'id': task.id,
            'title': task.title,
            'status': task.status,
            'priority': task.priority,
            'created_at': task.created_at.strftime('%Y-%m-%d %H:%M:%S'),
        }
        for task in tasks
    ]
    return JsonResponse(data, safe=False)

def api_task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    data = {
        'id': task.id,
        'title': task.title,
        'description': task.description,
        'status': task.status,
        'priority': task.priority,
        'due_date': str(task.due_date) if task.due_date else None,
        'created_at': task.created_at.strftime('%Y-%m-%d %H:%M:%S'),
        'updated_at': task.updated_at.strftime('%Y-%m-%d %H:%M:%S'),
        'is_completed': task.is_completed,
    }
    return JsonResponse(data)

def task_statistics(request):
    total = Task.objects.count()
    completed = Task.objects.filter(status='done').count()
    in_progress = Task.objects.filter(status='in_progress').count()
    todo = Task.objects.filter(status='todo').count()
    
    return render(request, 'tasks/statistics.html', {
        'total': total,
        'completed': completed,
        'in_progress': in_progress,
        'todo': todo,
    })