from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.db import migrations, models
import django.db.models.deletion


def cargar_estudiantes_iniciales(apps, schema_editor):
    app_label, model_name = settings.AUTH_USER_MODEL.split('.')
    Usuario = apps.get_model(app_label, model_name)
    Estudiante = apps.get_model('Base_App', 'Estudiante')

    estudiantes = [
        {
            'username': 'Jmora',
            'email': 'Jmora@correo.com',
            'password': 'Estudiante1*',
            'nombre_completo': 'Julian Mora',
        },
        {
            'username': 'Jrodriguez',
            'email': 'Jrodriguez@correo.com',
            'password': 'Estudiante2*',
            'nombre_completo': 'Juan Rodríguez',
        },
        {
            'username': 'Slopez',
            'email': 'Slopez@correo.com',
            'password': 'Estudiante3*',
            'nombre_completo': 'Sofía López',
        },
    ]

    for data in estudiantes:
        usuario, creado = Usuario.objects.get_or_create(
            username=data['username'],
            defaults={
                'email': data['email'],
                'is_staff': False,
                'is_superuser': False,
                'is_active': True,
            },
        )

        if creado:
            usuario.password = make_password(data['password'])
            usuario.save(update_fields=['password'])

        Estudiante.objects.update_or_create(
            usuario=usuario,
            defaults={
                'nombre_completo': data['nombre_completo'],
            },
        )


def revertir_estudiantes_iniciales(apps, schema_editor):
    app_label, model_name = settings.AUTH_USER_MODEL.split('.')
    Usuario = apps.get_model(app_label, model_name)
    Estudiante = apps.get_model('Base_App', 'Estudiante')

    usernames = ['Jmora', 'Jrodriguez', 'Slopez']

    Estudiante.objects.filter(usuario__username__in=usernames).delete()
    Usuario.objects.filter(username__in=usernames).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('Base_App', '0002_cargar_docentes_iniciales'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Estudiante',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre_completo', models.CharField(max_length=120)),
                ('usuario', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.RunPython(cargar_estudiantes_iniciales, revertir_estudiantes_iniciales),
    ]
