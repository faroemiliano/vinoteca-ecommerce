from django.urls import path
from rest_framework.routers import DefaultRouter
from api.views.viewVino import VinoViewSet
from api.views.viewVenta import VentaViewSet
from api.views.viewCarritoItem import CarritoItemViewSet
from api.views.viewCarrito import CarritoViewSet
from api.views.viewContacto import ContactoCreateView
from api.views.auth import LoginView, register_user

router = DefaultRouter()
router.register(r'vinos', VinoViewSet, basename='vino')
router.register(r'ventas', VentaViewSet, basename='venta')  # mejor plural
router.register(r'contacto', ContactoCreateView, basename='contacto')  
router.register(r'carrito', CarritoViewSet, basename='carrito')
router.register(r'carrito-item', CarritoItemViewSet, basename='carrito-item')


urlpatterns = [
    path('auth/login/', LoginView.as_view(), name='login'),
    path('auth/register/', register_user, name='register'),
]

urlpatterns += router.urls
