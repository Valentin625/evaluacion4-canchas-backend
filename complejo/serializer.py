from rest_framework import serializers
from .models import Disciplina, Cancha, Reserva


class DisciplinaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Disciplina
        fields = ['id', 'nombre', 'descripcion', 'jugadores_recomendados']


class CanchaSerializer(serializers.ModelSerializer):
    disciplina_nombre = serializers.ReadOnlyField(source='disciplina.nombre')
    superficie_display = serializers.ReadOnlyField(source='get_superficie_display')

    class Meta:
        model = Cancha
        fields = [
            'id',
            'codigo',
            'nombre',
            'disciplina',
            'disciplina_nombre',
            'superficie',
            'superficie_display',
            'valor_hora',
            'techada',
            'disponible',
        ]


class ReservaSerializer(serializers.ModelSerializer):
    cancha_nombre = serializers.ReadOnlyField(source='cancha.nombre')
    disciplina_nombre = serializers.ReadOnlyField(source='cancha.disciplina.nombre')
    total_pagar = serializers.SerializerMethodField()

    class Meta:
        model = Reserva
        fields = [
            'id',
            'cancha',
            'cancha_nombre',
            'disciplina_nombre',
            'cliente_nombre',
            'cliente_telefono',
            'fecha',
            'hora_inicio',
            'horas',
            'total_pagar',
            'estado',
            'creado_en',
        ]
        read_only_fields = ['id', 'creado_en']

    def get_total_pagar(self, obj):
        return obj.cancha.valor_hora * obj.horas
