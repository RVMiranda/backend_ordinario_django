from rest_framework.views import APIView
from rest_framework.response import Response
# from django.contrib.auth.hashers import make_password # Lo quitamos, usaremos set_password
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from .models import User
# IMPORTA TU SYNC
from .firebase_sync import sync_user_to_firebase

class RegisterView(APIView):
    def post(self, request):
        data = request.data
        
        plain_password = data["password"]

        # Creamos la instancia pero no guardamos aun
        user = User(
            username=data["username"],
            email=data["email"],
            institucion=data.get("institucion", "institucion_1")
        )
        
        # 1. Encriptamos para Django (BD Local)
        user.set_password(plain_password)
        user.save()

        # 2. Enviamos PLANO a Firebase
        sync_user_to_firebase(user, plain_password=plain_password)

        return Response({"message": "Usuario registrado y sincronizado en plano", "id": user.id})

class LoginView(APIView):
    def post(self, request):
        username_or_email = request.data.get("username")
        password = request.data.get("password")

        # Buscar por email si no existe como username
        try:
            user_obj = User.objects.get(email=username_or_email)
            username = user_obj.username
        except User.DoesNotExist:
            return Response({"error": "Credenciales inválidas"}, status=400)

        user = authenticate(username=username, password=password)

        if user is None:
            return Response({"error": "Credenciales inválidas"}, status=400)

        token, _ = Token.objects.get_or_create(user=user)

        return Response({
            "token": token.key,
            "user_id": user.id,
            "username": user.username,
            "email": user.email
        })