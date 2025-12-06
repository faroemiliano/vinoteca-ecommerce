from rest_framework import serializers
from api.models.carrito import Carrito, CarritoItem, Vino
from api.serializers.serializerVino import VinoSerializer

class CarritoItemSerializer(serializers.ModelSerializer):
    vino = VinoSerializer(read_only=True)
    vino_id = serializers.PrimaryKeyRelatedField(
        queryset=Vino.objects.all(), write_only=True, source='vino'
    )

    class Meta:
        model = CarritoItem
        fields = ['id', 'vino', 'vino_id', 'cantidad']

class CarritoSerializer(serializers.ModelSerializer):
    items = CarritoItemSerializer(many=True, read_only=True)

    class Meta:
        model = Carrito
        fields = ['id', 'usuario', 'items', 'creado_en', 'actualizado_en']
      