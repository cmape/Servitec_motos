from django.urls import path
from . import views

app_name = 'motos'
urlpatterns = [
    path('', views.MotoListView.as_view(), name='lista'),
    path('nuevo/', views.MotoCreateView.as_view(), name='crear'),
    path('<int:pk>/', views.MotoDetailView.as_view(), name='detalle'),
]
