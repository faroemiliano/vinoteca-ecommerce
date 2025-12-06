from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrReadOnly(BasePermission):
    """ Lectura para todos. Escritura para admin. """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user and request.user.is_staff


class IsSeller(BasePermission):
    """ Permite acciones solo a vendedores """
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.groups.filter(name="seller").exists()
        )


class IsOwnerOrAdmin(BasePermission):
    """ 
    Admin puede editar todo.
    Vendedor solo sus propios vinos.
    """
    def has_object_permission(self, request, view, obj):
        # Lectura para todos
        if request.method in SAFE_METHODS:
            return True

        # Admin puede todo
        if request.user.is_staff:
            return True

        # Vendedor solo su vino
        return obj.vendedor == request.user

class IsBuyer(BasePermission):
    """
    Permiso para compradores.
    Un comprador es cualquier usuario que esté en el grupo 'buyer' o 'seller'
    (ya que un vendedor también puede comprar).
    """
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and 
            (
                request.user.groups.filter(name="buyer").exists() or
                request.user.groups.filter(name="seller").exists()
            )
        )