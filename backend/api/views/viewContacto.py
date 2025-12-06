from rest_framework import viewsets
from api.models.contacto import Contacto
from api.serializers.serializerContacto import ContactoSerializer

class ContactoCreateView(viewsets.ModelViewSet):
    queryset = Contacto.objects.all()
    serializer_class = ContactoSerializer
    http_method_names = ['post']  # SOLO permitir POST
