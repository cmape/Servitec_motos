from django.test import TestCase
from clientes.models import Cliente
from .models import Moto

class MotoTest(TestCase):
    def setUp(self):
        self.cli = Cliente.objects.create(nombre='Test', cedula='1')
    def test_crear_moto(self):
        m = Moto.objects.create(cliente=self.cli, marca='Y', modelo='X')
        self.assertEqual(m.marca,'Y')
