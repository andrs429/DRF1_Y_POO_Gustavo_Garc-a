from django.http import HttpResponse
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics, status, viewsets
from rest_framework.decorators import api_view
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Autor, Libro
from .permissions import EsBibliotecarioOSoloLectura
from .serializers import AutorSerializer, LibroSerializer


def resumen(request):
    total = Libro.objects.count()
    return HttpResponse(
        f"Actualmente hay {total} libros registrados en la biblioteca."
    )


@api_view(['GET'])
def listado_libros(request):
    libros = Libro.objects.all().order_by('titulo')
    datos = [
        {
            'id': libro.id,
            'titulo': libro.titulo,
            'autor': libro.autor.nombre,
            'autor_nombre': libro.autor.nombre,
            'precio': libro.precio,
            'disponible': libro.disponible,
            'estado': 'Disponible' if libro.disponible else 'No disponible',
        }
        for libro in libros
    ]
    return Response(datos)


class AutorViewSet(viewsets.ModelViewSet):
    queryset = Autor.objects.all().order_by('nombre')
    serializer_class = AutorSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['nacionalidad']
    search_fields = ['nombre', 'nacionalidad']
    ordering_fields = ['id', 'nombre']


# PUT actualiza el recurso completo y exige enviar todos los campos; PATCH actualiza parcialmente y permite enviar solo los campos a modificar.
class LibroViewSet(viewsets.ModelViewSet):
    queryset = Libro.objects.all().order_by('titulo')
    serializer_class = LibroSerializer
    permission_classes = [EsBibliotecarioOSoloLectura]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['disponible', 'autor']
    search_fields = ['titulo', 'autor__nombre']
    ordering_fields = ['precio', 'fecha_publicacion', 'titulo']


class LibroDisponibleAPIView(APIView):
    """Devuelve solo los libros marcados como disponibles."""
    permission_classes = [AllowAny]

    def get(self, request):
        libros = Libro.objects.filter(disponible=True)
        serializer = LibroSerializer(libros, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = LibroSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


# Comparación: LibroDisponibleAPIView (manual) necesita ~15 líneas para GET, POST y validación; esta Generic View lo resuelve en ~4 líneas, ahorrando ~11.
class LibroListCreateView(generics.ListCreateAPIView):
    serializer_class = LibroSerializer

    def get_queryset(self):
        return Libro.objects.filter(disponible=True).order_by('titulo')


class LibroDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer
