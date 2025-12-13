"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from django.urls import path
from django.urls import include

urlpatterns = [
    # Panel de Administración de Django (el que ya usabas)
    path('admin/', admin.site.urls),
    
    # --- APLICACIÓN WEB (Para el Profesor) ---
    # Esto servirá el Dashboard en http://localhost:8000/
    path('', include('web.urls')), 
    
    # --- API ENDPOINTS (Para la App de iPhone) ---
    path("auth/", include("auth_app.urls")),
    path("materias/", include("materias.urls")),
    path("tareas/", include("tareas.urls")),
    path("calificaciones/", include("calificaciones.urls")),
    path("anuncios/", include("anuncios.urls")),
    # path("estudiantes/", include("estudiantes.urls")), # Descomenta si tienes API de estudiantes
]