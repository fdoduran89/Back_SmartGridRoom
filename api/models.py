# api/models.py
from django.db import models

# Modelo: Usuarios
class Usuario(models.Model):
    TIPO_BIOMETRIA_CHOICES = [
        ('HUELLA', 'Huella Dactilar'),
        ('IRIS', 'Escáner de Iris'),
        ('ROSTRO', 'Reconocimiento Facial'),
        ('NINGUNA', 'Ninguna'),
    ]
    idUsuario = models.AutoField(primary_key=True)
    documento = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15)
    estado = models.BooleanField(default=True)  # True: Activo, False: Inactivo
    fechaRegistro = models.DateTimeField(auto_now_add=True)
    tipoBiometria = models.CharField(max_length=10, choices=TIPO_BIOMETRIA_CHOICES, default='NINGUNA')
    datoBiometrico = models.TextField(blank=True, null=True)  # Almacenar dato biométrico (hash, etc.)

    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.documento}"

    class Meta:
        db_table = 'usuarios'
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

# Modelo: Roles
class Rol(models.Model):
    idRol = models.AutoField(primary_key=True)
    nombreRol = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombreRol

    class Meta:
        db_table = 'roles'

# Modelo: UsuarioRol (Relación muchos a muchos entre Usuario y Rol)
class UsuarioRol(models.Model):
    idUsuarioRol = models.AutoField(primary_key=True)
    idUsuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    idRol = models.ForeignKey(Rol, on_delete=models.CASCADE)
    fechaAsignacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'usuarios_roles'
        unique_together = (('idUsuario', 'idRol'),)  # Un usuario no puede tener el mismo rol dos veces

# Modelo: Salas
# Modelo: Salas
class Sala(models.Model):
    idSala = models.AutoField(primary_key=True)
    nombreSala = models.CharField(max_length=100)
    ubicacion = models.CharField(max_length=200)
    capacidad = models.IntegerField(default=0, help_text="Capacidad máxima de personas en la sala")  # ← NUEVO CAMPO
    estado = models.BooleanField(default=True)  # True: Disponible, False: Mantenimiento

    def __str__(self):
        return f"{self.nombreSala} (Capacidad: {self.capacidad})"

    class Meta:
        db_table = 'salas'

# Modelo: Horarios
class Horario(models.Model):
    DIAS_SEMANA = [
        ('LUN', 'Lunes'),
        ('MAR', 'Martes'),
        ('MIE', 'Miércoles'),
        ('JUE', 'Jueves'),
        ('VIE', 'Viernes'),
        ('SAB', 'Sábado'),
        ('DOM', 'Domingo'),
    ]
    idHorario = models.AutoField(primary_key=True)
    diaSemana = models.CharField(max_length=3, choices=DIAS_SEMANA)
    horaInicio = models.TimeField()
    horaFin = models.TimeField()
    estado = models.BooleanField(default=True)  # Activo/Inactivo

    class Meta:
        db_table = 'horarios'

# Modelo: AsignacionHorario (Relaciona Usuario, Sala y Horario)
class AsignacionHorario(models.Model):
    idAsignacion = models.AutoField(primary_key=True)
    idUsuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    idSala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    idHorario = models.ForeignKey(Horario, on_delete=models.CASCADE)
    fechaInicio = models.DateField()
    fechaFin = models.DateField()
    estado = models.BooleanField(default=True)  # Asignación activa/inactiva

    class Meta:
        db_table = 'asignaciones_horario'

# Modelo: Accesos (Registro de ingresos/salidas)
class Acceso(models.Model):
    ESTADO_ACCESO_CHOICES = [
        ('A', 'Autorizado'),
        ('D', 'Denegado'),
        ('P', 'Pendiente'),
    ]
    METODO_ACCESO_CHOICES = [
        ('TARJETA', 'Tarjeta RFID'),
        ('BIOMETRIA', 'Biometría'),
        ('MANUAL', 'Manual'),
    ]
    idAcceso = models.AutoField(primary_key=True)
    idUsuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    idSala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    fechaHoraIngreso = models.DateTimeField()
    fechaHoraSalida = models.DateTimeField(null=True, blank=True)
    estadoAcceso = models.CharField(max_length=1, choices=ESTADO_ACCESO_CHOICES, default='P')
    metodoAcceso = models.CharField(max_length=10, choices=METODO_ACCESO_CHOICES, default='TARJETA')

    class Meta:
        db_table = 'accesos'

# Modelo: EventosAcceso (Auditoría de eventos del sistema)
class EventoAcceso(models.Model):
    idEvento = models.AutoField(primary_key=True)
    idUsuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    idSala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    fechaHora = models.DateTimeField(auto_now_add=True)
    evento = models.CharField(max_length=100)  # Ej: "INTENTO_FUERA_HORARIO", "ACCESO_DENEGADO"
    detalle = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'eventos_acceso'
        verbose_name = 'Evento de Acceso'
        verbose_name_plural = 'Eventos de Acceso'