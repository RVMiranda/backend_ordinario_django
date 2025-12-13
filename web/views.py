from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView, UpdateView
from django.urls import reverse_lazy
from anuncios.models import Anuncio
from auth_app.models import User
from calificaciones.models import Calificacion
from estudiantes.models import Estudiante
from materias.models import Materia
from tareas.models import Tarea
from whitelabel.models import Institution

from auth_app.firebase_sync import sync_user_to_firebase

# Dashboard
def dashboard(request):
    # Contadores para el dashboard
    context = {
        'total_estudiantes': Estudiante.objects.count(),
        'total_materias': Materia.objects.count(),
        'total_tareas': Tarea.objects.count(),
        'total_anuncios': Anuncio.objects.count(),
    }
    return render(request, 'dashboard.html', context)

# --- ESTUDIANTES ---
class EstudianteListView(ListView):
    model = Estudiante
    template_name = 'estudiantes_list.html'
    context_object_name = 'estudiantes'

class EstudianteCreateView(CreateView):
    model = Estudiante
    template_name = 'form_generico.html'
    fields = '__all__'
    success_url = reverse_lazy('estudiante_list')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Registrar Estudiante"
        return ctx

class EstudianteUpdateView(UpdateView):
    model = Estudiante
    template_name = 'form_generico.html'
    fields = '__all__'
    success_url = reverse_lazy('estudiante_list')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Editar Estudiante"
        return ctx

# --- MATERIAS ---
class MateriaListView(ListView):
    model = Materia
    template_name = 'materias_list.html'
    context_object_name = 'materias'

class MateriaCreateView(CreateView):
    model = Materia
    template_name = 'form_generico.html'
    fields = '__all__'
    success_url = reverse_lazy('materia_list')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Crear Materia"
        return ctx

class MateriaUpdateView(UpdateView):
    model = Materia
    template_name = 'form_generico.html'
    fields = '__all__'
    success_url = reverse_lazy('materia_list')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Editar Materia"
        return ctx

# --- TAREAS ---
class TareaListView(ListView):
    model = Tarea
    template_name = 'tareas_list.html'
    context_object_name = 'tareas'

class TareaCreateView(CreateView):
    model = Tarea
    template_name = 'form_generico.html'
    fields = '__all__'
    success_url = reverse_lazy('tarea_list')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Crear Tarea"
        return ctx

class TareaUpdateView(UpdateView):
    model = Tarea
    template_name = 'form_generico.html'
    fields = '__all__'
    success_url = reverse_lazy('tarea_list')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Editar Tarea"
        return ctx

# --- CALIFICACIONES ---
class CalificacionListView(ListView):
    model = Calificacion
    template_name = 'calificaciones_list.html'
    context_object_name = 'calificaciones'

class CalificacionCreateView(CreateView):
    model = Calificacion
    template_name = 'form_generico.html'
    fields = '__all__'
    success_url = reverse_lazy('calificacion_list')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Registrar Calificación"
        return ctx

class CalificacionUpdateView(UpdateView):
    model = Calificacion
    template_name = 'form_generico.html'
    fields = '__all__'
    success_url = reverse_lazy('calificacion_list')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Editar Calificación"
        return ctx

# --- ANUNCIOS ---
class AnuncioListView(ListView):
    model = Anuncio
    template_name = 'anuncios_list.html'
    context_object_name = 'anuncios'

class AnuncioCreateView(CreateView):
    model = Anuncio
    template_name = 'form_generico.html'
    fields = '__all__'
    success_url = reverse_lazy('anuncio_list')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Crear Anuncio"
        return ctx

class AnuncioUpdateView(UpdateView):
    model = Anuncio
    template_name = 'form_generico.html'
    fields = '__all__'
    success_url = reverse_lazy('anuncio_list')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Editar Anuncio"
        return ctx
        
# --- INSTITUCIONES (Whitelabel) ---
class InstitucionListView(ListView):
    model = Institution
    template_name = 'instituciones_list.html'
    context_object_name = 'instituciones'

class InstitucionCreateView(CreateView):
    model = Institution
    template_name = 'form_generico.html'
    fields = '__all__'
    success_url = reverse_lazy('institucion_list')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Registrar Institución"
        return ctx

class InstitucionUpdateView(UpdateView):
    model = Institution
    template_name = 'form_generico.html'
    fields = '__all__'
    success_url = reverse_lazy('institucion_list')
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Editar Institución"
        return ctx

# --- USUARIOS (AUTH) ---
class UserListView(ListView):
    model = User
    template_name = 'users_list.html'
    context_object_name = 'usuarios'

class UserCreateView(CreateView):
    model = User
    template_name = 'form_generico.html'
    # Definimos explícitamente los campos para que salga el password
    fields = ['username', 'email', 'password', 'role', 'institucion']
    success_url = reverse_lazy('user_list')
    
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Registrar Nuevo Usuario"
        return ctx

    # ⚠️ MAGIA AQUÍ: Interceptamos el guardado para encriptar password y sincronizar
    def form_valid(self, form):
        user = form.save(commit=False)
        plain_password = form.cleaned_data['password']
        
        # 1. Encriptar para Django
        user.set_password(plain_password)
        user.save()
        
        # 2. Sincronizar con Firebase (enviando password plano si se requiere)
        sync_user_to_firebase(user, plain_password=plain_password)
        
        return redirect(self.success_url)

class UserUpdateView(UpdateView):
    model = User
    template_name = 'form_generico.html'
    # En edición quitamos el password para no romper el hash accidentalmente.
    # Si quieres cambiar password, mejor bórralo y créalo de nuevo por ahora.
    fields = ['username', 'email', 'role', 'institucion'] 
    success_url = reverse_lazy('user_list')
    
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = "Editar Usuario"
        return ctx
    
    def form_valid(self, form):
        response = super().form_valid(form)
        # Sincronizamos cambios (rol, email, etc) a Firebase
        sync_user_to_firebase(self.object) 
        return response