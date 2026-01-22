from django.core.management.base import BaseCommand
from bb.models import Bb

class Command(BaseCommand):
    help = 'Создает тестовые объявления'
    
    def handle(self, *args, **kwargs):
        titles = [
            "Продам ноутбук 1",
            "Куплю телефон 3",
            "Продам квартиру 2",
            "Ищу работу 4",
            "Отдам котенка 5",
            "Ремонт компьютеров 7",
            "Услуги грузчиков 6",
            "Обучение программированию 8",
            "Продам машину 9",
            "Сниму квартиру 0"
        ]
        
        for i, title in enumerate(titles, 1):
            Bb.objects.create(
                title=title,
                content=f"Содержание объявления {i}",
                price=i * 1000
            )
        
        self.stdout.write(self.style.SUCCESS('Создано 10 тестовых объявлений'))