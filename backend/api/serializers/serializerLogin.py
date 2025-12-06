from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from api.models.cliente import Cliente
from api.models.carrito import Carrito

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data["email"]
        password = data["password"]

        user = authenticate(username=email, password=password)

        if not user:
            raise serializers.ValidationError("Credenciales inválidas")

        token, _ = Token.objects.get_or_create(user=user)
        cliente = Cliente.objects.get(user=user)
        carrito = Carrito.objects.get(usuario=user)

        return {
            "user": user,
            "token": token.key,
            "rol": cliente.rol,
            "carrito_id": carrito.id
        }