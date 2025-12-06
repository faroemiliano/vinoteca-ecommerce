from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from api.serializers.serializerRegistro import RegisterSerializer
from api.serializers.serializerLogin import LoginSerializer
from api.models.cliente import Cliente
from api.models.carrito import Carrito

@api_view(["POST"])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    data = serializer.save()

    return Response(
        {
            "message": "Usuario creado correctamente",
            "email": data["user"].email,
            "rol": data["cliente"].rol,
            "carrito_id": data["carrito"].id,
            "token": data["token"]
        },
        status=status.HTTP_201_CREATED
    )



class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        return Response(serializer.validated_data)
