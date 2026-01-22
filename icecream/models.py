from django.db import models
from django.core.exceptions import ValidationError

def validate_positive(value):
    if value < 0:
        raise ValidationError('Значение должно быть положительным или нулем')

class IceCreamKiosk(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    opening_time = models.TimeField()
    closing_time = models.TimeField()
    
    def get_id_name(self):
        return f"{self.id}: {self.name}"
    
    def get_working_hours(self):
        return f"{self.opening_time} - {self.closing_time}"
    
    def __str__(self):
        return self.name

class IceCream(models.Model):
    name = models.CharField(max_length=100)
    flavor = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=5, decimal_places=2, validators=[validate_positive])
    available = models.BooleanField(default=True)
    kiosk = models.ForeignKey(IceCreamKiosk, on_delete=models.CASCADE, related_name='icecreams')
    
    def get_id_flavor(self):
        return f"{self.id}: {self.flavor}"
    
    def __str__(self):
        return f"{self.name} ({self.flavor})"

class Parent(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(validators=[validate_positive])
    
    def get_id_age(self):
        return f"{self.id}: {self.age} лет"
    
    def __str__(self):
        return self.name

class Child(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(validators=[validate_positive])
    parent = models.ForeignKey(Parent, on_delete=models.CASCADE, related_name='children')
    
    def get_id_parent(self):
        return f"{self.id}: {self.parent.name}"
    
    def __str__(self):
        return self.name