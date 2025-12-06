from rest_framework import viewsets
from api.models.venta import Venta
from api.serializers.serializerVenta import VentaSerializer
from api.permissions import IsSeller, IsAdminOrReadOnly

class VentaViewSet(viewsets.ModelViewSet):
    queryset = Venta.objects.all()
    serializer_class = VentaSerializer
    permission_classes = [IsSeller | IsAdminOrReadOnly]