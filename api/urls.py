# api/urls.py
from django.urls import path, re_path
from . import views

urlpatterns = [
    # Usuarios - Acepta con o sin barra final
    re_path(r'^usuarios/?$', views.UsuarioListCreateView.as_view(), name='usuario-list-create'),
    re_path(r'^usuarios/(?P<idUsuario>\d+)/?$', views.UsuarioRetrieveUpdateDestroyView.as_view(),
            name='usuario-detail'),

    # Roles
    re_path(r'^roles/?$', views.RolListCreateView.as_view(), name='rol-list-create'),
    re_path(r'^roles/(?P<idRol>\d+)/?$', views.RolRetrieveUpdateDestroyView.as_view(), name='rol-detail'),

    # UsuarioRol
    re_path(r'^usuarios-roles/?$', views.UsuarioRolListCreateView.as_view(), name='usuariorol-list-create'),
    re_path(r'^usuarios-roles/(?P<idUsuarioRol>\d+)/?$', views.UsuarioRolRetrieveUpdateDestroyView.as_view(),
            name='usuariorol-detail'),

    # Salas
    re_path(r'^salas/?$', views.SalaListCreateView.as_view(), name='sala-list-create'),
    re_path(r'^salas/(?P<idSala>\d+)/?$', views.SalaRetrieveUpdateDestroyView.as_view(), name='sala-detail'),

    # Horarios
    re_path(r'^horarios/?$', views.HorarioListCreateView.as_view(), name='horario-list-create'),
    re_path(r'^horarios/(?P<idHorario>\d+)/?$', views.HorarioRetrieveUpdateDestroyView.as_view(),
            name='horario-detail'),

    # Asignaciones Horario
    re_path(r'^asignaciones/?$', views.AsignacionHorarioListCreateView.as_view(), name='asignacion-list-create'),
    re_path(r'^asignaciones/(?P<idAsignacion>\d+)/?$', views.AsignacionHorarioRetrieveUpdateDestroyView.as_view(),
            name='asignacion-detail'),

    # Accesos
    re_path(r'^accesos/?$', views.AccesoListCreateView.as_view(), name='acceso-list-create'),
    re_path(r'^accesos/(?P<idAcceso>\d+)/?$', views.AccesoRetrieveUpdateDestroyView.as_view(), name='acceso-detail'),

    # Eventos Acceso
    re_path(r'^eventos/?$', views.EventoAccesoListCreateView.as_view(), name='evento-list-create'),
    re_path(r'^eventos/(?P<idEvento>\d+)/?$', views.EventoAccesoRetrieveUpdateDestroyView.as_view(),
            name='evento-detail'),
]