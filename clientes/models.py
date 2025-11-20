from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=120)
    cedula = models.CharField(max_length=30, unique=True)
    telefono = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} ({self.cedula})"
