# Documento Breve de Diseño

## Decisiones principales

### Modelos
- `Estudiante`: perfil de estudiante ligado a autenticación (`usuario`, `nombre_completo`).
- `Docente`: representa al docente (`nombre`, `correo`).
- `Evaluacion`: representa la evaluación de un estudiante a un docente (`estudiante`, `docente`, `calificacion`, `comentario`, `fecha_creacion`).
- `User` de Django se mantiene para autenticación y se relaciona 1:1 con `Estudiante`.

### Flujo funcional
1. El estudiante inicia sesión en `/login/`.
2. Consulta la lista de docentes en `/docentes/`.
3. Registra su evaluación en `/docentes/<id_docente>/evaluar/`.
4. Consulta evaluaciones y promedio en `/docentes/<id_docente>/evaluaciones/`.

### Validaciones y robustez
- `calificacion` se valida entre 1 y 5 en el formulario.
- Vistas protegidas con `@login_required`.
- Manejo amigable para error CSRF mediante `CSRF_FAILURE_VIEW` personalizado.
- Carga inicial de estudiantes en migración para facilitar pruebas sin depender de superusuario.

### Simplicidad
- Interfaz con plantillas Django y Bootstrap básico.
- Sin permisos avanzados ni roles complejos.
- Sin funcionalidades fuera de alcance (edición/eliminación de evaluaciones).

### Asunciones
- Los usuarios por defecto para pruebas son `Jmora`, `Jrodriguez` y `Slopez`.
- Los docentes se cargan automáticamente por migración inicial.
- El superusuario queda como opción de administración, no como requisito para usar el módulo.
