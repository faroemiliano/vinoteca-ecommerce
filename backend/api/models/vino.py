from django.db import models
from django.contrib.auth.models import User
class Vino(models.Model):
    TIPO_OPCIONES = [
        ('tinto', 'Tinto'),
        ('blanco', 'Blanco'),
        ('rosado', 'Rosado'),
        ('espumante', 'Espumante'),
        ('dulce', 'Dulce'),
    ]

    nombre = models.CharField(max_length=100)
    bodega = models.CharField(max_length=100)
    ano = models.IntegerField()
    tipo = models.CharField(max_length=50, choices=TIPO_OPCIONES, default='tinto')
    uva = models.CharField(max_length=100)
    pais = models.CharField(max_length=100, default='Argentina')
    region = models.CharField(max_length=100, default='Mendoza')
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    imagen = models.ImageField(upload_to='vinos/', null=True, blank=True)
    descripcion = models.TextField(null=True, blank=True)
    graduacion_alcoholica = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    puntaje = models.DecimalField(max_digits=3, decimal_places=1, null=True, blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    activo = models.BooleanField(default=True)
    vendedor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="vinos",
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.nombre} ({self.ano}) - {self.bodega}"
