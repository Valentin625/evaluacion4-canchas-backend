from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, DjangoModelPermissionsOrAnonReadOnly
from rest_framework.response import Response

from .models import Disciplina, Cancha, Reserva
from .serializer import DisciplinaSerializer, CanchaSerializer, ReservaSerializer


# ==============================================================================
# VISTA FRONT END (Requisito 5)
# ==============================================================================
def frontend_index(request):
    """Renderiza la interfaz HTML del Complejo Deportivo que consume la API RESTful."""
    return render(request, 'complejo/index.html')


# ==============================================================================
# API RESTFUL - DISCIPLINAS (CRUD completo: GET, POST, PUT, PATCH, DELETE)
# ==============================================================================
@api_view(['GET', 'POST'])
# Requisito 4.2: No decorada con IsAuthenticated inicialmente.
# En la revisión en clases, descomentar la siguiente línea para exigir JWT:
# @permission_classes([IsAuthenticated])
def disciplina_list_create(request):
    if request.method == 'GET':
        disciplinas = Disciplina.objects.all()
        serializer = DisciplinaSerializer(disciplinas, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = DisciplinaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
# @permission_classes([IsAuthenticated])
def disciplina_detail(request, pk):
    try:
        disciplina = Disciplina.objects.get(pk=pk)
    except Disciplina.DoesNotExist:
        return Response({'error': 'Disciplina no encontrada'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = DisciplinaSerializer(disciplina)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method in ['PUT', 'PATCH']:
        partial = request.method == 'PATCH'
        serializer = DisciplinaSerializer(disciplina, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        disciplina.delete()
        return Response({'mensaje': 'Disciplina eliminada correctamente'}, status=status.HTTP_204_NO_CONTENT)


# ==============================================================================
# API RESTFUL - CANCHAS DEPORTIVAS (CRUD completo: GET, POST, PUT, PATCH, DELETE)
# ==============================================================================
@api_view(['GET', 'POST'])
# Requisito 4.2: No decorada con IsAuthenticated inicialmente.
# En la revisión en clases, descomentar la siguiente línea para exigir token JWT:
# @permission_classes([IsAuthenticated])
def cancha_list_create(request):
    if request.method == 'GET':
        canchas = Cancha.objects.select_related('disciplina').all()
        serializer = CanchaSerializer(canchas, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = CanchaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
# Requisito 4.2: Descomentar en clase para activar protección JWT:
# @permission_classes([IsAuthenticated])
def cancha_detail(request, pk):
    try:
        cancha = Cancha.objects.get(pk=pk)
    except Cancha.DoesNotExist:
        return Response({'error': 'Cancha no encontrada'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = CanchaSerializer(cancha)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method in ['PUT', 'PATCH']:
        partial = request.method == 'PATCH'
        serializer = CanchaSerializer(cancha, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        cancha.delete()
        return Response({'mensaje': 'Cancha eliminada correctamente'}, status=status.HTTP_204_NO_CONTENT)


# ==============================================================================
# API RESTFUL - RESERVAS DE CANCHAS (CRUD completo: GET, POST, PUT, PATCH, DELETE)
# ==============================================================================
@api_view(['GET', 'POST'])
# Requisito 4.2: Descomentar en clase para activar protección JWT:
# @permission_classes([IsAuthenticated])
def reserva_list_create(request):
    if request.method == 'GET':
        reservas = Reserva.objects.select_related('cancha', 'cancha__disciplina').all()
        serializer = ReservaSerializer(reservas, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = ReservaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
# @permission_classes([IsAuthenticated])
def reserva_detail(request, pk):
    try:
        reserva = Reserva.objects.get(pk=pk)
    except Reserva.DoesNotExist:
        return Response({'error': 'Reserva no encontrada'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = ReservaSerializer(reserva)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method in ['PUT', 'PATCH']:
        partial = request.method == 'PATCH'
        serializer = ReservaSerializer(reserva, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        reserva.delete()
        return Response({'mensaje': 'Reserva eliminada correctamente'}, status=status.HTTP_204_NO_CONTENT)


# ==============================================================================
# ENDPOINT ADICIONAL CON PERMISOS DE GRUPO (Requisito 2.2)
# Permite demostrar en vivo la restricción de un usuario con grupo limitado
# ==============================================================================
@api_view(['GET', 'POST'])
@permission_classes([DjangoModelPermissionsOrAnonReadOnly])
def cancha_con_permisos_grupo(request):
    """
    Endpoint complementario para demostrar restricción por Grupo de Django:
    - El usuario 'recepcionista1' del grupo 'Recepcion_Solo_Lectura' (solo view_cancha)
      puede consultar con GET (200 OK), pero recibe 403 Forbidden al intentar POST.
    - El superusuario 'admin' sí puede crear canchas.
    """
    queryset = Cancha.objects.select_related('disciplina').all()
    if request.method == 'GET':
        serializer = CanchaSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    serializer = CanchaSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
