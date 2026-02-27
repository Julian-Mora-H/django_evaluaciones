from django.contrib import admin
from .models import Docente, Evaluacion, Estudiante


@admin.register(Estudiante)
class AdminEstudiante(admin.ModelAdmin):
    list_display = ('nombre_completo', 'usuario')
    search_fields = ('nombre_completo', 'usuario__username', 'usuario__email')

@admin.register(Docente)
class AdminDocente(admin.ModelAdmin):
    list_display = ('nombre', 'correo')
    search_fields = ('nombre', 'correo')


@admin.register(Evaluacion)
class AdminEvaluacion(admin.ModelAdmin):
    list_display = ('docente', 'estudiante', 'calificacion', 'fecha_creacion')
    list_filter = ('docente', 'calificacion', 'fecha_creacion')
    search_fields = ('docente__nombre', 'estudiante__username', 'estudiante__email')
