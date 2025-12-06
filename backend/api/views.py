from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Vino
from .serializers import VinoSerializer

class VinoListCreate(generics.ListCreateAPIView):
    queryset = Vino.objects.all()
    serializer_class = VinoSerializer
