from django import forms
from .models import OrdenTrabajo, DetalleServicio, Pago

class OrdenForm(forms.ModelForm):
    class Meta:
        model = OrdenTrabajo
        fields = ['moto','descripcion_problema']

class DetalleForm(forms.ModelForm):
    class Meta:
        model = DetalleServicio
        fields = ['servicio','cantidad','precio_unit']

class PagoForm(forms.ModelForm):
    class Meta:
        model = Pago
        fields = ['monto','metodo']
