from django.db import models
from django.contrib.auth.models import User

class Cliente(models.Model):
    ROLE_CHOICES = (
        ("vendedor", "Vendedor"),
        ("comprador", "Comprador"),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    rol = models.CharField(max_length=20, choices=ROLE_CHOICES)

    def __str__(self):
        return self.user.email
