from django.shortcuts import render
from .models import Bb

def bb_list(request):
    bbs = Bb.objects.all()
    return render(request, 'bb/list.html', {'bbs': bbs})