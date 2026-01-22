from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Task
from django.views.generic import TemplateView
from .forms import TaskForm
from .mixins import SuccessMessageMixin, TaskFilterMixin
from datetime import date

class TaskListView(ListView):
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'
    
    def get_queryset(self):
        queryset = Task.objects.all().order_by('-created_at')
        status = self.request.GET.get('status')
        priority = self.request.GET.get('priority')
        
        if status:
            queryset = queryset.filter(status=status)
        if priority:
            queryset = queryset.filter(priority=priority)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Все задачи'
        context['today'] = date.today()
        context['tasks_todo'] = Task.objects.filter(status='todo')
        context['tasks_in_progress'] = Task.objects.filter(status='in_progress')
        context['tasks_done'] = Task.objects.filter(status='done')
        context['tasks_archived'] = Task.objects.filter(status='archived')
        return context



class TaskDetailView(DetailView):
    model = Task
    template_name = 'tasks/task_detail.html'
    context_object_name = 'task'

class TaskCreateView(SuccessMessageMixin, CreateView):
    success_message = "Задача создана успешно"
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Создать задачу'
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Задача создана успешно')
        return super().form_valid(form)

class TaskUpdateView(SuccessMessageMixin, UpdateView):
    success_message = "Задача создана успешно"
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    
    def get_success_url(self):
        return reverse_lazy('task_detail', kwargs={'pk': self.object.pk})
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Редактировать задачу'
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Задача обновлена')
        return super().form_valid(form)

class TaskDeleteView(DeleteView):
    model = Task
    template_name = 'tasks/task_confirm_delete.html'
    success_url = reverse_lazy('task_list')
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Задача удалена')
        return super().delete(request, *args, **kwargs)

class TaskCompleteView(View):
    def post(self, request, task_id):
        task = get_object_or_404(Task, id=task_id)
        task.status = 'done'
        task.is_completed = True
        task.save()
        messages.success(request, 'Задача отмечена как выполненная')
        return redirect('task_list')

class TaskArchiveView(View):
    def post(self, request, task_id):
        task = get_object_or_404(Task, id=task_id)
        task.status = 'archived'
        task.save()
        messages.success(request, 'Задача перемещена в архив')
        return redirect('task_list')

class TaskRestoreView(View):
    def post(self, request, task_id):
        task = get_object_or_404(Task, id=task_id)
        task.status = 'todo'
        task.save()
        messages.success(request, 'Задача восстановлена')
        return redirect('task_list')

class TasksByStatusView(ListView):
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'
    
    def get_queryset(self):
        status = self.kwargs['status']
        return Task.objects.filter(status=status)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        status = self.kwargs['status']
        status_display = dict(Task.STATUS_CHOICES).get(status, status)
        context['title'] = f'Задачи со статусом: {status_display}'
        return context

class TasksByPriorityView(ListView):
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'
    
    def get_queryset(self):
        priority = self.kwargs['priority']
        return Task.objects.filter(priority=priority)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        priority = self.kwargs['priority']
        context['title'] = f'Задачи с приоритетом: {priority}'
        return context

class TaskSearchView(View):
    def get(self, request):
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

class ApiTaskListView(View):
    def get(self, request):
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

class ApiTaskDetailView(View):
    def get(self, request, task_id):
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

from django.db.models import Count

class TaskStatisticsView(View):
    def get(self, request):
        total = Task.objects.count()
        completed = Task.objects.filter(status='done').count()
        in_progress = Task.objects.filter(status='in_progress').count()
        todo = Task.objects.filter(status='todo').count()
        
        completed_percentage = round((completed / total * 100) if total > 0 else 0, 1)
        in_progress_percentage = round((in_progress / total * 100) if total > 0 else 0, 1)
        todo_percentage = round((todo / total * 100) if total > 0 else 0, 1)
        
        priority_stats = []
        for i in range(1, 5):
            count = Task.objects.filter(priority=i).count()
            percentage = round((count / total * 100) if total > 0 else 0, 1)
            priority_stats.append({
                'priority': i,
                'count': count,
                'percentage': percentage
            })

        from datetime import datetime, timedelta
        month_ago = datetime.now() - timedelta(days=30)
        recent_tasks = Task.objects.filter(created_at__gte=month_ago).count()
        avg_per_day = recent_tasks / 30 if recent_tasks > 0 else 0
        
        return render(request, 'tasks/statistics.html', {
            'total': total,
            'completed': completed,
            'in_progress': in_progress,
            'todo': todo,
            'completed_percentage': completed_percentage,
            'in_progress_percentage': in_progress_percentage,
            'todo_percentage': todo_percentage,
            'priority_stats': priority_stats,
            'recent_tasks': recent_tasks,
            'avg_per_day': avg_per_day,
        })

class TaskExportView(View):
    def get(self, request):
        tasks = Task.objects.all()
        csv_content = "ID,Title,Status,Priority,Due Date,Created\n"
        
        for task in tasks:
            csv_content += f"{task.id},{task.title},{task.status},{task.priority},{task.due_date},{task.created_at}\n"
        
        response = HttpResponse(csv_content, content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="tasks_export.csv"'
        return response

class TaskImportView(View):
    def get(self, request):
        return render(request, 'tasks/import.html')
    
    def post(self, request):
        messages.info(request, 'Функция импорта в разработке')
        return redirect('task_list')

class TaskDashboardView(TemplateView):
    template_name = 'tasks/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_tasks'] = Task.objects.count()
        context['recent_tasks'] = Task.objects.order_by('-created_at')[:5]
        context['high_priority_tasks'] = Task.objects.filter(priority=1)[:5]
        return context

class TaskBulkDeleteView(View):
    def post(self, request):
        task_ids = request.POST.getlist('task_ids')
        if task_ids:
            Task.objects.filter(id__in=task_ids).delete()
            messages.success(request, f'Удалено {len(task_ids)} задач')
        return redirect('task_list')