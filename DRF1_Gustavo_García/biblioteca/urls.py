from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register('autores', views.AutorViewSet, basename='autor')
router.register('libros', views.LibroViewSet, basename='libro')

urlpatterns = [
    path('resumen/', views.resumen, name='resumen'),
    path('api/libros/', views.listado_libros, name='api_libros'),
    path('libros/disponibles/', views.LibroDisponibleAPIView.as_view(), name='libros_disponibles'),
    path('libros/disponibles-generic/', views.LibroListCreateView.as_view(), name='libros_disponibles_generic'),
    path('libros/detalle/<int:pk>/', views.LibroDetailView.as_view(), name='libro_detalle'),
    path('', include(router.urls)),
]
