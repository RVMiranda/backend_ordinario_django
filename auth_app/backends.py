import os
from typing import Optional

from django.contrib.auth import get_user_model

User = get_user_model()


class HardcodedBackend:
    """Backend temporal y MUY INSEGURO para pruebas locales.

    Comportamiento:
    - Se activa solo si `ENABLE_HARDCODE_AUTH` está en ('True','1','true').
    - Acepta la contraseña plana definida en `HARDCODE_PASSWORD` (por defecto "hardcoding").
    - Si el usuario no existe lo crea con `is_staff=True` (para permitir acceso al admin).

    Advertencia: No usar en producción. Está diseñado sólo para desarrollo/local.
    """

    def authenticate(self, request, username: Optional[str] = None, password: Optional[str] = None, **kwargs):
        enabled = os.environ.get('ENABLE_HARDCODE_AUTH', 'False') in ('True', '1', 'true')
        if not enabled:
            return None

        expected = os.environ.get('HARDCODE_PASSWORD', 'hardcoding')
        if password != expected:
            return None

        if username is None:
            # intentar obtener el campo username de kwargs (por si se pasa otro nombre)
            username = kwargs.get(User.USERNAME_FIELD) or 'testuser'

        user, created = User.objects.get_or_create(
            **{User.USERNAME_FIELD: username},
            defaults={'email': kwargs.get('email', '')},
        )

        if created:
            # No establecemos una contraseña utilizable para no interferir con backends normales.
            user.set_unusable_password()
            user.is_staff = True
            # Opcional: marcar superuser si coincide con var de entorno
            if username == os.environ.get('HARDCODE_SUPERUSER'):
                user.is_superuser = True
            user.save()

        return user

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None
