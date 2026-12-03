# Evaluación Sumativa N° 4 - Complejo Deportivo (Canchas, Disciplinas y Reservas)

Proyecto nuevo construido desde cero con temática de **Complejo Deportivo**, cumpliendo cada ítem de la pauta 2026:

## 1. Instalación y Ejecución (Windows PowerShell)

```powershell
cd Evaluacion4_CanchasDeportivas_v2
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python inicializar_datos.py

python manage.py runserver
```

## 2. Credenciales Creadas

* **Superusuario (Admin total):** `admin` / `admin1234`
* **Usuario sin privilegios (Grupo `Recepcion_Solo_Lectura`):** `recepcionista1` / `recepcion1234`

## 3. Endpoints y Vistas

* **Front End Web (CRUD Canchas y Reservas):** `http://127.0.0.1:8000/`
* **Panel Admin en español (`es-ES`):** `http://127.0.0.1:8000/admin/`
* **API Disciplinas:** `http://127.0.0.1:8000/api/disciplinas/` y `/api/disciplinas/1/`
* **API Canchas:** `http://127.0.0.1:8000/api/canchas/` y `/api/canchas/1/`
* **API Reservas:** `http://127.0.0.1:8000/api/reservas/` y `/api/reservas/1/`
* **API Prueba de Permisos de Grupo:** `http://127.0.0.1:8000/api/canchas-grupo/`
* **JWT Token:** `http://127.0.0.1:8000/api/token/` y `http://127.0.0.1:8000/api/token/refresh/`

## 4. Activar `IsAuthenticated` en la revisión en clases (Punto 4.2)

1. Abre `complejo/views.py`.
2. Descomenta `# @permission_classes([IsAuthenticated])` en `cancha_list_create`, `cancha_detail` o `reserva_list_create`.
3. Guarda el archivo y prueba sin token (devuelve `401 Unauthorized`) y con token JWT desde el Front End o Postman.
