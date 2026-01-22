from django.db import models

class Bb(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    published = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title