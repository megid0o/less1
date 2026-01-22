from django.core.management.base import BaseCommand
from icecream.models import IceCreamKiosk, IceCream, Parent, Child

class Command(BaseCommand):
    help = 'Создает тестовые данные'
    
    def handle(self, *args, **kwargs):
        kiosk1 = IceCreamKiosk.objects.create(
            name="Мороженное у озера",
            location="Центральный парк",
            opening_time="10:00",
            closing_time="22:00"
        )
        
        IceCream.objects.create(
            name="Пломбир",
            flavor="Ваниль",
            price=2.50,
            kiosk=kiosk1
        )
        
        IceCream.objects.create(
            name="Шоколадное",
            flavor="Шоколад",
            price=3.00,
            kiosk=kiosk1
        )
        
        parent = Parent.objects.create(
            name="Иван Петров",
            age=35
        )
        
        Child.objects.create(
            name="Мария Петрова",
            age=10,
            parent=parent
        )
        
        self.stdout.write(self.style.SUCCESS('Тестовые данные созданы'))