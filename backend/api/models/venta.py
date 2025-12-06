from django.db import models
from .vino import Vino
from .cliente import Cliente

class Venta(models.Model):
    ESTADO_OPCIONES = [
        ('pendiente', 'Pendiente'),
        ('pagada', 'Pagada'),
        ('cancelada', 'Cancelada'),
    ]

    METODO_PAGO = [
        ('efectivo', 'Efectivo'),
        ('tarjeta', 'Tarjeta'),
        ('transferencia', 'Transferencia'),
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    vino = models.ForeignKey(Vino, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2, default=0
                                          )
    descuento = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    fecha = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=ESTADO_OPCIONES, default='pendiente')
    metodo_pago = models.CharField(max_length=20, choices=METODO_PAGO, default='efectivo')
    comentarios = models.TextField(null=True, blank=True)

    def save(self, *args, **kwargs):
        self.total = self.cantidad * self.precio_unitario * (1 - self.descuento/100)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.cliente} - {self.vino} ({self.cantidad})"
