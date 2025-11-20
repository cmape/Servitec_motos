from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import OrdenTrabajo
from .forms import OrdenForm

class OrdenListView(ListView):
    model = OrdenTrabajo
    template_name = 'ordenes/lista.html'

class OrdenDetailView(DetailView):
    model = OrdenTrabajo
    template_name = 'ordenes/detalle.html'

class OrdenCreateView(CreateView):
    model = OrdenTrabajo
    form_class = OrdenForm
    template_name = 'ordenes/form.html'
    success_url = reverse_lazy('ordenes:lista')
