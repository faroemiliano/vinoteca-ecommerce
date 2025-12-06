from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from api.models.cliente import Cliente
from api.models.carrito import Carrito

class RegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True)
    rol = serializers.ChoiceField(choices=Cliente.ROLE_CHOICES, required=True)

    class Meta:
        model = User
        fields = ("email", "password", "rol")

    def create(self, validated_data):
        email = validated_data["email"]
        password = validated_data["password"]
        rol = validated_data["rol"]

        # Crear usuario usando email como username
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )

        # Crear cliente
        cliente = Cliente.objects.create(user=user, rol=rol)

        # Crear carrito
        carrito = Carrito.objects.create(usuario=user)

        # Crear token
        token = Token.objects.create(user=user)

        return {
            "user": user,
            "cliente": cliente,
            "carrito": carrito,
            "token": token.key
        }
