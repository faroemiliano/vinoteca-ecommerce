from rest_framework import serializers
from backend.api.models.cliente import Cliente

class VinoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'
