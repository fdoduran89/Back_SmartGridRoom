# api/views.py
from rest_framework import generics
from .models import Usuario, Rol, UsuarioRol, Sala, Horario, AsignacionHorario, Acceso, EventoAcceso
from .serializers import (
    UsuarioSerializer, RolSerializer, UsuarioRolSerializer, SalaSerializer,
    HorarioSerializer, AsignacionHorarioSerializer, AccesoSerializer, EventoAccesoSerializer
)

# Vistas para Usuario
class UsuarioListCreateView(generics.ListCreateAPIView):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

class UsuarioRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    lookup_field = 'idUsuario'  # Buscar por idUsuario en lugar de pk

# Vistas para Rol
class RolListCreateView(generics.ListCreateAPIView):
    queryset = Rol.objects.all()
    serializer_class = RolSerializer

class RolRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Rol.objects.all()
    serializer_class = RolSerializer
    lookup_field = 'idRol'

# Vistas para UsuarioRol
class UsuarioRolListCreateView(generics.ListCreateAPIView):
    queryset = UsuarioRol.objects.all()
    serializer_class = UsuarioRolSerializer

class UsuarioRolRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = UsuarioRol.objects.all()
    serializer_class = UsuarioRolSerializer
    lookup_field = 'idUsuarioRol'

# Vistas para Sala
class SalaListCreateView(generics.ListCreateAPIView):
    queryset = Sala.objects.all()
    serializer_class = SalaSerializer

class SalaRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Sala.objects.all()
    serializer_class = SalaSerializer
    lookup_field = 'idSala'

# Vistas para Horario
class HorarioListCreateView(generics.ListCreateAPIView):
    queryset = Horario.objects.all()
    serializer_class = HorarioSerializer

class HorarioRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Horario.objects.all()
    serializer_class = HorarioSerializer
    lookup_field = 'idHorario'

# Vistas para AsignacionHorario
class AsignacionHorarioListCreateView(generics.ListCreateAPIView):
    queryset = AsignacionHorario.objects.all()
    serializer_class = AsignacionHorarioSerializer

class AsignacionHorarioRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = AsignacionHorario.objects.all()
    serializer_class = AsignacionHorarioSerializer
    lookup_field = 'idAsignacion'

# Vistas para Acceso
class AccesoListCreateView(generics.ListCreateAPIView):
    queryset = Acceso.objects.all()
    serializer_class = AccesoSerializer

class AccesoRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Acceso.objects.all()
    serializer_class = AccesoSerializer
    lookup_field = 'idAcceso'

# Vistas para EventoAcceso
class EventoAccesoListCreateView(generics.ListCreateAPIView):
    queryset = EventoAcceso.objects.all()
    serializer_class = EventoAccesoSerializer

class EventoAccesoRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = EventoAcceso.objects.all()
    serializer_class = EventoAccesoSerializer
    lookup_field = 'idEvento'