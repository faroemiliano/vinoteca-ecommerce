from django.contrib import admin

from api.models import Venta, Vino, Cliente, Contacto

# Register your models here.
admin.site.register(Vino)
admin.site.register(Contacto)

admin.site.register(Venta)