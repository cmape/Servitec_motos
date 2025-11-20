from django.contrib import admin
from .models import OrdenTrabajo, Servicio, DetalleServicio, Pago

class DetalleInline(admin.TabularInline):
    model = DetalleServicio
    extra = 0

@admin.register(OrdenTrabajo)
class OrdenAdmin(admin.ModelAdmin):
    list_display = ('id','moto','fecha_apertura','cerrado')
    list_filter = ('cerrado',)
    inlines = [DetalleInline]

@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ('nombre','precio')

@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ('orden','monto','metodo','fecha')
