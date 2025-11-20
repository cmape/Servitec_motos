from django.db import models
from motos.models import Moto

class Servicio(models.Model):
    nombre = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nombre

class OrdenTrabajo(models.Model):
    moto = models.ForeignKey(Moto, on_delete=models.CASCADE, related_name='ordenes')
    descripcion_problema = models.TextField()
    fecha_apertura = models.DateTimeField(auto_now_add=True)
    fecha_cierre = models.DateTimeField(null=True, blank=True)
    cerrado = models.BooleanField(default=False)
    servicios = models.ManyToManyField(Servicio, through='DetalleServicio')

    def total(self):
        return sum(det.total() for det in self.detalles.all())

    def __str__(self):
        return f"Orden #{self.id} - {self.moto}"

class DetalleServicio(models.Model):
    orden = models.ForeignKey(OrdenTrabajo, on_delete=models.CASCADE, related_name='detalles')
    servicio = models.ForeignKey(Servicio, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField(default=1)
    precio_unit = models.DecimalField(max_digits=10, decimal_places=2)

    def total(self):
        return self.cantidad * self.precio_unit

class Pago(models.Model):
    orden = models.ForeignKey(OrdenTrabajo, on_delete=models.CASCADE, related_name='pagos')
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    metodo = models.CharField(max_length=50)
    fecha = models.DateTimeField(auto_now_add=True)
