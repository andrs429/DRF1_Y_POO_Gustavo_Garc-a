from rest_framework.permissions import BasePermission


class EsBibliotecarioOSoloLectura(BasePermission):
    """Permite lectura pública y escritura solo a bibliotecarios o administradores."""

    def has_permission(self, request, view):
        if request.method in ('GET', 'HEAD', 'OPTIONS'):
            return True

        return (
            request.user
            and request.user.is_authenticated
            and (
                request.user.is_staff
                or request.user.groups.filter(name='bibliotecarios').exists()
            )
        )
