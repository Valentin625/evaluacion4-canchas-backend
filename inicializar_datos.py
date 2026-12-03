import os
import datetime
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from complejo.models import Disciplina, Cancha, Reserva


def run():
    # 1.2 Crear superusuario
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@complejodeportivo.cl', 'admin1234')
        print("[OK] Superusuario creado -> usuario: admin | clave: admin1234")
    else:
        print("[INFO] Superusuario 'admin' ya existe.")

    # 2.2 Crear grupo con permisos limitados (solo lectura de canchas, disciplinas y reservas)
    grupo_recepcion, _ = Group.objects.get_or_create(name='Recepcion_Solo_Lectura')
    ct_disciplina = ContentType.objects.get_for_model(Disciplina)
    ct_cancha = ContentType.objects.get_for_model(Cancha)
    ct_reserva = ContentType.objects.get_for_model(Reserva)

    permisos_lectura = Permission.objects.filter(
        content_type__in=[ct_disciplina, ct_cancha, ct_reserva],
        codename__startswith='view_'
    )
    grupo_recepcion.permissions.set(permisos_lectura)
    print("[OK] Grupo 'Recepcion_Solo_Lectura' configurado con permisos de solo lectura.")

    # 2.1 Crear usuario adicional sin privilegios de superusuario asignado al grupo
    recepcionista, created = User.objects.get_or_create(
        username='recepcionista1',
        defaults={
            'email': 'recepcion@complejodeportivo.cl',
            'is_staff': True,       # Puede entrar al Admin pero solo verá lo que su grupo permite
            'is_superuser': False,  # Sin privilegios de superusuario
        }
    )
    if created:
        recepcionista.set_password('recepcion1234')
        recepcionista.save()
    recepcionista.groups.add(grupo_recepcion)
    print("[OK] Usuario limitado creado -> usuario: recepcionista1 | clave: recepcion1234 | grupo: Recepcion_Solo_Lectura")

    # Datos iniciales de Disciplinas, Canchas y Reservas
    d_futbolito, _ = Disciplina.objects.get_or_create(
        nombre='Futbolito 7v7',
        defaults={'descripcion': 'Canchas de futbolito con iluminación LED', 'jugadores_recomendados': 14}
    )
    d_padel, _ = Disciplina.objects.get_or_create(
        nombre='Pádel',
        defaults={'descripcion': 'Canchas panorámicas de cristal templado', 'jugadores_recomendados': 4}
    )
    d_tenis, _ = Disciplina.objects.get_or_create(
        nombre='Tenis',
        defaults={'descripcion': 'Canchas reglamentarias individuales y dobles', 'jugadores_recomendados': 2}
    )

    c1, _ = Cancha.objects.get_or_create(
        codigo='CAN-01',
        defaults={
            'nombre': 'Cancha Futbolito Principal',
            'disciplina': d_futbolito,
            'superficie': 'PASTO_SINTETICO',
            'valor_hora': 32000,
            'techada': False,
            'disponible': True,
        }
    )
    c2, _ = Cancha.objects.get_or_create(
        codigo='CAN-02',
        defaults={
            'nombre': 'Cancha Pádel Panorámica 1',
            'disciplina': d_padel,
            'superficie': 'PASTO_SINTETICO',
            'valor_hora': 22000,
            'techada': True,
            'disponible': True,
        }
    )
    c3, _ = Cancha.objects.get_or_create(
        codigo='CAN-03',
        defaults={
            'nombre': 'Court Central Tenis',
            'disciplina': d_tenis,
            'superficie': 'CARPETA',
            'valor_hora': 16000,
            'techada': False,
            'disponible': True,
        }
    )

    Reserva.objects.get_or_create(
        cancha=c1,
        cliente_nombre='Carlos Mendoza',
        fecha=datetime.date.today(),
        hora_inicio=datetime.time(20, 0),
        defaults={
            'cliente_telefono': '+56987654321',
            'horas': 1,
            'estado': 'CONFIRMADA',
        }
    )
    Reserva.objects.get_or_create(
        cancha=c2,
        cliente_nombre='Valentina Rojas',
        fecha=datetime.date.today(),
        hora_inicio=datetime.time(19, 0),
        defaults={
            'cliente_telefono': '+56911223344',
            'horas': 2,
            'estado': 'CONFIRMADA',
        }
    )
    print("[OK] Disciplinas, Canchas y Reservas de ejemplo cargadas.")


if __name__ == '__main__':
    run()
