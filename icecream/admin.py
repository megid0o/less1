from django.contrib import admin
from .models import IceCreamKiosk, IceCream, Parent, Child

admin.site.register(IceCreamKiosk)
admin.site.register(IceCream)
admin.site.register(Parent)
admin.site.register(Child)