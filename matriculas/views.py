from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Matricula


def resumen(request):
    total = Matricula.objects.count()
    return HttpResponse(f"Actualmente hay {total} matrículas registradas.")


@api_view(['GET'])
def listado_matriculas(request):
    matriculas = Matricula.objects.select_related('estudiante', 'curso').all()
    datos = [
        {
            "id": m.id,
            "estudiante": str(m.estudiante),
            "curso": m.curso.nombre,
            "fecha_matricula": m.fecha_matricula,
            "activa": m.activa,
        }
        for m in matriculas
    ]
    return Response(datos)
