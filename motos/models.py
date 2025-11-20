from django.db import models
from clientes.models import Cliente

class Moto(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='motos')
    marca = models.CharField(max_length=80)
    modelo = models.CharField(max_length=80)
    placa = models.CharField(max_length=20, blank=True)
    kilometraje = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.placa})"
