from rest_framework.viewsets import ModelViewSet
from rest_framework.authentication import TokenAuthentication
from api.permissions import IsAdminOrReadOnly, IsSeller, IsOwnerOrAdmin
from api.models import Vino
from api.serializers.serializerVino import VinoSerializer


class VinoViewSet(ModelViewSet):
    queryset = Vino.objects.all()
    serializer_class = VinoSerializer
    authentication_classes = [TokenAuthentication]

    def get_permissions(self):
        # 👉 Editar o borrar: solo vendedor dueño o admin
        if self.action in ["update", "partial_update", "destroy"]:
            return [IsOwnerOrAdmin()]

        # 👉 Crear: admin o vendedor
        if self.action == "create":
            return [IsAdminOrReadOnly() | IsSeller()]

        # 👉 Listar / obtener detalle: todos pueden
        return [IsAdminOrReadOnly()]

    def perform_create(self, serializer):
        serializer.save(vendedor=self.request.user)
