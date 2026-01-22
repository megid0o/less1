from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('myapp.urls')),
    path('icecream/', include('icecream.urls')),
    path('bb/', include('bb.urls')),
    path('tasks/', include('tasks.urls')),
]