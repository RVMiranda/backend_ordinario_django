from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django import forms
from .models import User
from .firebase_sync import sync_user_to_firebase 

class CustomUserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, required=False, help_text="Escribe para cambiar la contraseña.")

    class Meta:
        model = User
        fields = ("username", "email", "password", "role", "institucion")

    def save(self, commit=True):
        # Mantenemos esta parte para que la contraseña se encripte correctamente en Django
        user = super().save(commit=False)
        
        plain_password = self.cleaned_data.get("password")
        if plain_password:
            user.set_password(plain_password)
            
        if commit:
            user.save()
            
        return user

class CustomUserAdmin(UserAdmin):
    form = CustomUserForm
    add_form = CustomUserForm
    model = User

    list_display = ("username", "email", "role", "institucion", "is_staff")
    
    fieldsets = (
        (None, {"fields": ("username", "email", "password")}),
        ("Información adicional", {"fields": ("role", "institucion")}),
        ("Permisos", {"fields": ("is_active", "is_staff", "is_superuser")}),
    )
    
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("username", "email", "password", "role", "institucion"),
        }),
    )

    # --- AQUÍ ESTÁ LA MAGIA QUE FALTABA ---
    def save_model(self, request, obj, form, change):
        # 1. Guardamos en Django (esto dispara el signal, pero sin password)
        super().save_model(request, obj, form, change)
        
        # 2. Rescatamos la contraseña del formulario
        plain_password = form.cleaned_data.get("password")
        
        # 3. Forzamos el envío a Firebase
        if plain_password:
            print(f"🚀 DEBUG FINAL: Enviando password plano a Firebase: {plain_password}")
            sync_user_to_firebase(obj, plain_password=plain_password)
        else:
            # Si no hay password, solo aseguramos que los otros datos estén sync
            sync_user_to_firebase(obj)

admin.site.register(User, CustomUserAdmin)