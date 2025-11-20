from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import Moto
from .forms import MotoForm

class MotoListView(ListView):
    model = Moto
    template_name = 'motos/lista.html'

class MotoDetailView(DetailView):
    model = Moto
    template_name = 'motos/detalle.html'

class MotoCreateView(CreateView):
    model = Moto
    form_class = MotoForm
    template_name = 'motos/form.html'
    success_url = reverse_lazy('motos:lista')
