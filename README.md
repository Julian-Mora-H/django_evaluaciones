# Prueba Técnica de Django - Módulo de Evaluaciones

## 1) Requisitos
- Python 3.10+
- pip

## 2) Instalación
1. Crear y activar entorno virtual:
   - Windows (PowerShell):
     - `python -m venv venv`
     - `venv\Scripts\Activate.ps1`
2. Instalar dependencias:
   - `pip install -r requirements.txt`
3. Entrar al proyecto Django:
   - `cd Evaluation_Project`
4. Aplicar migraciones:
   - `python manage.py migrate`
5. Ejecutar servidor:
   - `python manage.py runserver`

## 3) URLs principales
- Login: `http://127.0.0.1:8000/login/`
- Lista de docentes: `http://127.0.0.1:8000/docentes/`
- Evaluar docente: `http://127.0.0.1:8000/docentes/<id_docente>/evaluar/`
- Ver evaluaciones: `http://127.0.0.1:8000/docentes/<id_docente>/evaluaciones/`
- Admin: `http://127.0.0.1:8000/admin/`

## 4) Flujo de uso rápido
1. Ejecutar migraciones para crear estructura y datos iniciales.
2. Iniciar sesión en `/login/` con un estudiante por defecto.
3. Ir a `/docentes/`, evaluar y ver evaluaciones por docente.
4. (Opcional) Ingresar a `/admin/` con superusuario para administración.

## 5) Credenciales de prueba
Para seguridad, no se dejan credenciales hardcodeadas en el repositorio.
Después de ejecutar `python manage.py migrate`, se cargan automáticamente 3 estudiantes:
- Usuario: `Jmora` | Contraseña: `Estudiante1*`
- Usuario: `Jrodriguez` | Contraseña: `Estudiante2*`
- Usuario: `Slopez` | Contraseña: `Estudiante3*`

Si necesitas administración del sistema, puedes crear un superusuario opcional con:
- `python manage.py createsuperuser`

## 6) Notas
- Base de datos: SQLite (`db.sqlite3`).
- El sistema usa autenticación de Django.
- Se utiliza el modelo `Estudiante` como perfil de dominio vinculado a `User`.
- La calificación se valida en rango de 1 a 5.
- Convención del proyecto: nombres de dominio en español (`Estudiante`, `Docente`, `Evaluacion`, `calificacion`, `comentario`).

## 7) Entrega recomendada
Para enviar la prueba, comprime la carpeta raíz `Evaluation/` en un archivo `.zip`.

### Incluir
- `README.md`
- `DESIGN.md`
- `requirements.txt`
- Carpeta `Evaluation_Project/` con el código fuente

### Excluir
- `venv/`
- `__pycache__/`
- `.vscode/`
- `db.sqlite3` (se crea con migraciones)

### Pasos de verificación antes de enviar
1. Descomprimir en otra carpeta.
2. Crear entorno virtual e instalar dependencias.
3. Ejecutar `python manage.py migrate`.
4. Ejecutar `python manage.py runserver`.
5. Confirmar login con usuarios de prueba y flujo de `/docentes/`.
