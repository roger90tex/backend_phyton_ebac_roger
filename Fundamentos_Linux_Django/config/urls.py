from django.contrib import admin
from django.urls import path
from miapp.views import inicio

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio),
]
