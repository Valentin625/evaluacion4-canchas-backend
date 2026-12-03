from django.contrib import admin
from .models import Disciplina, Cancha, Reserva


@admin.register(Disciplina)
class DisciplinaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'jugadores_recomendados', 'descripcion')
    search_fields = ('nombre',)


@admin.register(Cancha)
class CanchaAdmin(admin.ModelAdmin):
    list_display = ('id', 'codigo', 'nombre', 'disciplina', 'superficie', 'valor_hora', 'techada', 'disponible')
    list_filter = ('disciplina', 'superficie', 'techada', 'disponible')
    search_fields = ('codigo', 'nombre')
    list_editable = ('valor_hora', 'disponible')


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('id', 'cancha', 'cliente_nombre', 'cliente_telefono', 'fecha', 'hora_inicio', 'horas', 'estado')
    list_filter = ('estado', 'fecha', 'cancha')
    search_fields = ('cliente_nombre', 'cliente_telefono', 'cancha__nombre')
    list_editable = ('estado',)
