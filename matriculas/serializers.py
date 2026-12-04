from rest_framework import serializers
from .models import Matricula


class MatriculaSerializer(serializers.ModelSerializer):
    estudiante_nombre = serializers.CharField(
        source='estudiante.__str__', read_only=True
    )
    curso_nombre = serializers.CharField(source='curso.nombre', read_only=True)

    class Meta:
        model = Matricula
        fields = [
            'id',
            'estudiante',
            'estudiante_nombre',
            'curso',
            'curso_nombre',
            'fecha_matricula',
            'activa',
        ]
