from django.db import models


class Disciplina(models.Model):
    nombre = models.CharField(max_length=100, unique=True, verbose_name="Nombre de la Disciplina")
    descripcion = models.TextField(blank=True, verbose_name="Descripción")
    jugadores_recomendados = models.PositiveIntegerField(default=10, verbose_name="Jugadores Recomendados")

    class Meta:
        verbose_name = "Disciplina"
        verbose_name_plural = "Disciplinas"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Cancha(models.Model):
    SUPERFICIES = [
        ('PASTO_SINTETICO', 'Pasto Sintético'),
        ('PASTO_NATURAL', 'Pasto Natural'),
        ('CARPETA', 'Carpeta / Arcilla'),
        ('PARQUET', 'Parquet / Gimnasio'),
    ]

    codigo = models.CharField(max_length=20, unique=True, verbose_name="Código de Cancha")
    nombre = models.CharField(max_length=120, verbose_name="Nombre de la Cancha")
    disciplina = models.ForeignKey(
        Disciplina,
        on_delete=models.CASCADE,
        related_name='canchas',
        verbose_name="Disciplina"
    )
    superficie = models.CharField(
        max_length=30,
        choices=SUPERFICIES,
        default='PASTO_SINTETICO',
        verbose_name="Tipo de Superficie"
    )
    valor_hora = models.PositiveIntegerField(verbose_name="Valor por Hora (CLP)")
    techada = models.BooleanField(default=False, verbose_name="Cancha Techada")
    disponible = models.BooleanField(default=True, verbose_name="Disponible")

    class Meta:
        verbose_name = "Cancha"
        verbose_name_plural = "Canchas"
        ordering = ['codigo']

    def __str__(self):
        return f"{self.codigo} - {self.nombre} ({self.disciplina.nombre})"


class Reserva(models.Model):
    ESTADOS = [
        ('PENDIENTE', 'Pendiente'),
        ('CONFIRMADA', 'Confirmada'),
        ('CANCELADA', 'Cancelada'),
    ]

    cancha = models.ForeignKey(
        Cancha,
        on_delete=models.CASCADE,
        related_name='reservas',
        verbose_name="Cancha Reservada"
    )
    cliente_nombre = models.CharField(max_length=150, verbose_name="Nombre del Cliente")
    cliente_telefono = models.CharField(max_length=20, verbose_name="Teléfono de Contacto")
    fecha = models.DateField(verbose_name="Fecha de Reserva")
    hora_inicio = models.TimeField(verbose_name="Hora de Inicio")
    horas = models.PositiveIntegerField(default=1, verbose_name="Cantidad de Horas")
    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='CONFIRMADA',
        verbose_name="Estado"
    )
    creado_en = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")

    class Meta:
        verbose_name = "Reserva"
        verbose_name_plural = "Reservas"
        ordering = ['-fecha', '-hora_inicio']

    def __str__(self):
        return f"Reserva #{self.id} - {self.cancha.nombre} ({self.cliente_nombre} - {self.fecha})"
