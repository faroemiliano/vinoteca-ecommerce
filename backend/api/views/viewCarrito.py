from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response
from api.models.carrito import Carrito
from api.serializers.serializerCarrito import CarritoSerializer
from api.permissions import IsBuyer

class CarritoViewSet(viewsets.ModelViewSet):
    serializer_class = CarritoSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsBuyer]

    def get_queryset(self):
        return Carrito.objects.filter(usuario=self.request.user)

    def create(self, request, *args, **kwargs):
        usuario = request.user
        carrito_existente = Carrito.objects.filter(usuario=usuario).first()

        if carrito_existente:
            return Response(
                {"detail": "El usuario ya tiene un carrito activo."},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(usuario=usuario)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
