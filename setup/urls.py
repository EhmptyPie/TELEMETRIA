"""
URL configuration for setup project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from api_telemetria.api import viewsets

route = routers.DefaultRouter()
route.register(r'marca', viewsets.MarcaViewSet, basename='Marca')
route.register(r'veiculo', viewsets.VeiculoViewSet, basename='Veiculo')
route.register(r'modelo', viewsets.ModeloViewSet, basename='Modelo')
route.register(r'medicao_veiculo', viewsets.MedicaoVeiculoViewSet, basename='MedicaoVeiculo')
route.register(r'medicao', viewsets.MedicaoViewSet, basename='Medicao')
route.register(r'unidade_medida', viewsets.UnidadeMedidaViewSet, basename='UnidadeMedida')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(route.urls)),
]
