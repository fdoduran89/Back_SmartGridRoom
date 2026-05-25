# Back_SmartGridRoom/urls.py
from django.contrib import admin
from django.urls import path, include  # Importante: include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Incluimos todas las URLs de nuestra API bajo el prefijo 'api/ControlAcceso/'
    path('api/ControlAcceso/', include('api.urls')),
]