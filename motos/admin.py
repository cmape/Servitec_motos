from django.contrib import admin
from .models import Moto

@admin.register(Moto)
class MotoAdmin(admin.ModelAdmin):
    list_display = ('marca','modelo','placa','cliente')
    search_fields = ('placa','cliente__nombre')
