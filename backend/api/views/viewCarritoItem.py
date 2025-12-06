from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from api.models.carrito import CarritoItem, Carrito
from api.serializers.serializerCarrito import CarritoItemSerializer

class CarritoItemViewSet(viewsets.ModelViewSet):
    serializer_class = CarritoItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CarritoItem.objects.filter(carrito__usuario=self.request.user)

    def perform_create(self, serializer):
        carrito, _ = Carrito.objects.get_or_create(usuario=self.request.user)
        serializer.save(carrito=carrito)
