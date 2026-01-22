from django.core.management.base import BaseCommand
from tasks.models import Task
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Создает тестовые задачи'
    
    def handle(self, *args, **kwargs):
        tasks = [
            {
                'title': 'Изучить Django контроллеры',
                'description': 'Изучить все виды контроллеров в Django',
                'status': 'done',
                'priority': 1,
                'due_date': date.today() - timedelta(days=1),
            },
            {
                'title': 'Создать приложение Лист задач',
                'description': 'Реализовать все CRUD операции',
                'status': 'in_progress',
                'priority': 1,
                'due_date': date.today() + timedelta(days=2),
            },
            {
                'title': 'Написать тесты для приложения',
                'description': 'Создать unit тесты для всех контроллеров',
                'status': 'todo',
                'priority': 2,
                'due_date': date.today() + timedelta(days=5),
            },
            {
                'title': 'Оптимизировать запросы к БД',
                'description': 'Добавить индексы и оптимизировать запросы',
                'status': 'todo',
                'priority': 3,
            },
            {
                'title': 'Добавить аутентификацию',
                'description': 'Реализовать систему входа и регистрации',
                'status': 'archived',
                'priority': 4,
            },
        ]
        
        for task_data in tasks:
            Task.objects.create(**task_data)
        
        self.stdout.write(self.style.SUCCESS(f'Создано {len(tasks)} тестовых задач'))