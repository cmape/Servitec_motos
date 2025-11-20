from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('clientes.urls')),
    path('motos/', include('motos.urls')),
    path('ordenes/', include('ordenes.urls')),
]
