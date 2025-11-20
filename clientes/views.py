from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import Cliente
from .forms import ClienteForm

class ClienteListView(ListView):
    model = Cliente
    template_name = 'clientes/lista.html'
    paginate_by = 20

class ClienteDetailView(DetailView):
    model = Cliente
    template_name = 'clientes/detalle.html'

class ClienteCreateView(CreateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'clientes/form.html'
    success_url = reverse_lazy('clientes:lista')
