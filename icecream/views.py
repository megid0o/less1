from django.shortcuts import render
from .models import IceCreamKiosk, IceCream

def index(request):
    return render(request, 'icecream/index.html')

def kiosk_list(request):
    kiosks = IceCreamKiosk.objects.all()
    return render(request, 'icecream/kiosk_list.html', {'kiosks': kiosks})

def icecream_list(request):
    icecreams = IceCream.objects.all()
    return render(request, 'icecream/icecream_list.html', {'icecreams': icecreams})