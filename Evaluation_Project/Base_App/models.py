from django.db import models
from django.contrib.auth.models import User


class Estudiante(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    nombre_completo = models.CharField(max_length=120)

    def __str__(self):
        return f"{self.nombre_completo} ({self.usuario.username})"

class Docente(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)

    def __str__(self):
        return self.nombre

class Evaluacion(models.Model):
    estudiante = models.ForeignKey(User, on_delete=models.CASCADE)
    docente = models.ForeignKey(Docente, on_delete=models.CASCADE)
    calificacion = models.IntegerField()
    comentario = models.TextField(blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Evaluación de {self.docente.nombre} por {self.estudiante.username}"

