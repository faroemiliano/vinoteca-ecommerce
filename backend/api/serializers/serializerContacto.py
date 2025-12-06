from rest_framework import serializers
from api.models.contacto import Contacto

class ContactoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contacto
        fields = "__all__"
        read_only_fields = ['fecha']    