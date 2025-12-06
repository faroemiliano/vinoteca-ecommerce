from rest_framework import serializers
from api.models.vino import Vino

class VinoSerializer(serializers.ModelSerializer):
    imagen = serializers.ImageField( allow_null=True)

    class Meta:
        model = Vino
        fields = '__all__'
