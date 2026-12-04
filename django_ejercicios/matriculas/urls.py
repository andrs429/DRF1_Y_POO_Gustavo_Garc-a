from django.urls import path
from matriculas import views

urlpatterns = [
    path('', views.resumen, name="resumen_matriculas"),
    path('resumen/', views.resumen, name='resumen_matriculas'),
    path('api/matriculas/', views.listado_matriculas, name='api_matriculas'),
]
