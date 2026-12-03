from django.urls import path
from . import views

urlpatterns = [
    # Front End HTML (Requisito 5)
    path('', views.frontend_index, name='frontend_index'),

    # API Disciplinas (CRUD completo)
    path('api/disciplinas/', views.disciplina_list_create, name='api_disciplinas'),
    path('api/disciplinas/<int:pk>/', views.disciplina_detail, name='api_disciplina_detalle'),

    # API Canchas Deportivas (CRUD completo)
    path('api/canchas/', views.cancha_list_create, name='api_canchas'),
    path('api/canchas/<int:pk>/', views.cancha_detail, name='api_cancha_detalle'),

    # API Reservas (CRUD completo)
    path('api/reservas/', views.reserva_list_create, name='api_reservas'),
    path('api/reservas/<int:pk>/', views.reserva_detail, name='api_reserva_detalle'),

    # Endpoint de demostración de permisos de Grupo (Requisito 2.2)
    path('api/canchas-grupo/', views.cancha_con_permisos_grupo, name='api_canchas_grupo'),
]
