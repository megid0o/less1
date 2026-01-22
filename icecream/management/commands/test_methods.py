from django.core.management.base import BaseCommand
from icecream.models import IceCreamKiosk, IceCream, Parent, Child

class Command(BaseCommand):
    help = 'Тестирует методы моделей'
    
    def handle(self, *args, **kwargs):
        kiosk = IceCreamKiosk.objects.create(
            name="Тестовый киоск",
            location="Тестовая",
            opening_time="09:00",
            closing_time="21:00"
        )
        
        print(f"Метод get_id_name: {kiosk.get_id_name()}")
        print(f"Метод get_working_hours: {kiosk.get_working_hours()}")
        
        icecream = IceCream.objects.create(
            name="Тестовое",
            flavor="Ваниль",
            price=2.50,
            kiosk=kiosk
        )
        
        print(f"Метод get_id_flavor: {icecream.get_id_flavor()}")
        
        parent = Parent.objects.create(
            name="Тест Родитель",
            age=30
        )
        
        print(f"Метод get_id_age: {parent.get_id_age()}")
        
        child = Child.objects.create(
            name="Тест Ребенок",
            age=5,
            parent=parent
        )
        
        print(f"Метод get_id_parent: {child.get_id_parent()}")
        
        self.stdout.write(self.style.SUCCESS('Тест методов выполнен'))