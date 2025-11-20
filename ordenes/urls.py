from django.urls import path
from . import views

app_name = 'ordenes'
urlpatterns = [
    path('', views.OrdenListView.as_view(), name='lista'),
    path('nuevo/', views.OrdenCreateView.as_view(), name='crear'),
    path('<int:pk>/', views.OrdenDetailView.as_view(), name='detalle'),
]
