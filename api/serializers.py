# api/serializers.py
from rest_framework import serializers
from .models import Usuario, Rol, UsuarioRol, Sala, Horario, AsignacionHorario, Acceso, EventoAcceso

class UsuarioSerializer(serializers.ModelSerializer):
    # Validaciones personalizadas
    def validate_documento(self, value):
        if len(value) < 5:
            raise serializers.ValidationError("El documento debe tener al menos 5 caracteres.")
        return value

    def validate_correo(self, value):
        if Usuario.objects.filter(correo=value).exists():
            # En creación, evitar duplicados; en actualización, excluir el propio
            request = self.context.get('request')
            if request and request.method == 'POST':
                raise serializers.ValidationError("Ya existe un usuario con este correo.")
            elif request and request.method == 'PUT' or request.method == 'PATCH':
                instance = self.instance
                if instance and instance.correo != value:
                    if Usuario.objects.filter(correo=value).exists():
                        raise serializers.ValidationError("Ya existe un usuario con este correo.")
        return value

    class Meta:
        model = Usuario
        fields = '__all__'  # Incluye todos los campos
        read_only_fields = ['idUsuario', 'fechaRegistro']

class RolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rol
        fields = '__all__'

class UsuarioRolSerializer(serializers.ModelSerializer):
    # Para mostrar datos anidados (opcional)
    usuario_detalle = UsuarioSerializer(source='idUsuario', read_only=True)
    rol_detalle = RolSerializer(source='idRol', read_only=True)

    class Meta:
        model = UsuarioRol
        fields = '__all__'
        read_only_fields = ['idUsuarioRol', 'fechaAsignacion']

class SalaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sala
        fields = '__all__'

class HorarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Horario
        fields = '__all__'

class AsignacionHorarioSerializer(serializers.ModelSerializer):
    # Validación: Fecha inicio no puede ser mayor que fecha fin
    def validate(self, data):
        if data['fechaInicio'] > data['fechaFin']:
            raise serializers.ValidationError("La fecha de inicio debe ser anterior a la fecha de fin.")
        return data

    class Meta:
        model = AsignacionHorario
        fields = '__all__'

class AccesoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Acceso
        fields = '__all__'

class EventoAccesoSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventoAcceso
        fields = '__all__'
        read_only_fields = ['idEvento', 'fechaHora']