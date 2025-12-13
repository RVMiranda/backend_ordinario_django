from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # --- GESTIÓN DE ESTUDIANTES ---
    path('gestion/estudiantes/', views.EstudianteListView.as_view(), name='estudiante_list'),
    path('gestion/estudiantes/crear/', views.EstudianteCreateView.as_view(), name='estudiante_create'),
    path('gestion/estudiantes/editar/<int:pk>/', views.EstudianteUpdateView.as_view(), name='estudiante_update'),
    
    # --- GESTIÓN DE MATERIAS (Nuevo) ---
    path('gestion/materias/', views.MateriaListView.as_view(), name='materia_list'),
    path('gestion/materias/crear/', views.MateriaCreateView.as_view(), name='materia_create'),
    path('gestion/materias/editar/<int:pk>/', views.MateriaUpdateView.as_view(), name='materia_update'),

    # --- GESTIÓN DE TAREAS ---
    path('gestion/tareas/', views.TareaListView.as_view(), name='tarea_list'),
    path('gestion/tareas/crear/', views.TareaCreateView.as_view(), name='tarea_create'),
    path('gestion/tareas/editar/<int:pk>/', views.TareaUpdateView.as_view(), name='tarea_update'), # Agregué editar por si acaso
    
    # --- GESTIÓN DE CALIFICACIONES ---
    path('gestion/calificaciones/', views.CalificacionListView.as_view(), name='calificacion_list'),
    path('gestion/calificaciones/crear/', views.CalificacionCreateView.as_view(), name='calificacion_create'),
    path('gestion/calificaciones/editar/<int:pk>/', views.CalificacionUpdateView.as_view(), name='calificacion_update'),

    # --- GESTIÓN DE ANUNCIOS (Nuevo) ---
    path('gestion/anuncios/', views.AnuncioListView.as_view(), name='anuncio_list'),
    path('gestion/anuncios/crear/', views.AnuncioCreateView.as_view(), name='anuncio_create'),
    path('gestion/anuncios/editar/<int:pk>/', views.AnuncioUpdateView.as_view(), name='anuncio_update'),
    
    # --- GESTIÓN DE INSTITUCIONES (Whitelabel - Nuevo) ---
    path('gestion/instituciones/', views.InstitucionListView.as_view(), name='institucion_list'),
    path('gestion/instituciones/crear/', views.InstitucionCreateView.as_view(), name='institucion_create'),
    path('gestion/instituciones/editar/<int:pk>/', views.InstitucionUpdateView.as_view(), name='institucion_update'),

    # --- GESTIÓN DE USUARIOS (AUTH) ---
    path('gestion/usuarios/', views.UserListView.as_view(), name='user_list'),
    path('gestion/usuarios/crear/', views.UserCreateView.as_view(), name='user_create'),
    path('gestion/usuarios/editar/<int:pk>/', views.UserUpdateView.as_view(), name='user_update'),
]