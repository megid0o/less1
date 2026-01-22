from django.core.management.base import BaseCommand
from bb.models import Bb

class Command(BaseCommand):
    help = 'Обновляет заголовки Bb и удаляет записи с нечетными цифрами'
    
    def handle(self, *args, **kwargs):
        bbs = Bb.objects.all()
        
        for bb in bbs:
            old_title = bb.title
            bb.title = f"{bb.title} ({bb.id})"
            bb.save()
            self.stdout.write(f'Обновлено: {old_title} -> {bb.title}')
        
        for bb in Bb.objects.all():
            if any(char.isdigit() and int(char) % 2 != 0 for char in bb.title):
                self.stdout.write(f'Удалено: {bb.title}')
                bb.delete()
        
        self.stdout.write(self.style.SUCCESS('Операция завершена'))