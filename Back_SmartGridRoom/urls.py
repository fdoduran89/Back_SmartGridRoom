from django.contrib import admin
from django.urls import path, include  # ← VERIFICAR QUE 'include' ESTÉ IMPORTADO

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/ControlAcceso/', include('api.urls')),  # ← VERIFICAR ESTA LÍNEA
]