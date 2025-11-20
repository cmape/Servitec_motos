from django.test import TestCase
from .models import Cliente

class ClienteTest(TestCase):
    def test_crear_cliente(self):
        c = Cliente.objects.create(nombre='Ana', cedula='900')
        self.assertEqual(c.nombre,'Ana')
