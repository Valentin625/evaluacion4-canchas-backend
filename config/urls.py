from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

# Requisito 1.3: Personalización de bienvenida y títulos del Panel de Administración
admin.site.site_header = "Panel de Administración - Complejo Deportivo y Canchas"
admin.site.site_title = "Administración Complejo Deportivo"
admin.site.index_title = "Bienvenido al Gestor de Canchas, Disciplinas y Reservas"

urlpatterns = [
    # Requisito 1.1: Panel de administración habilitado
    path('admin/', admin.site.urls),

    # Requisito 4.1: Endpoints JWT (obtención y refresco de token)
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Requisito 3 y 5: Rutas de la aplicación (API RESTful + Front End)
    path('', include('complejo.urls')),
]
