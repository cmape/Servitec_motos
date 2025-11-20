from django.test import TestCase
from clientes.models import Cliente
from motos.models import Moto
from .models import OrdenTrabajo, Servicio, DetalleServicio

class OrdenTest(TestCase):
    def setUp(self):
        cli = Cliente.objects.create(nombre='Test', cedula='99')
        moto = Moto.objects.create(cliente=cli, marca='Honda', modelo='XR')
        self.orden = OrdenTrabajo.objects.create(moto=moto, descripcion_problema='ruido')
        self.serv = Servicio.objects.create(nombre='Cambio aceite', precio=20000)

    def test_total(self):
        det = DetalleServicio.objects.create(orden=self.orden, servicio=self.serv, cantidad=2, precio_unit=20000)
        self.assertEqual(self.orden.total(), 40000)
