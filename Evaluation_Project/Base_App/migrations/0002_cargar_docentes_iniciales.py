from django.db import migrations


def cargar_docentes_iniciales(apps, schema_editor):
    Docente = apps.get_model('Base_App', 'Docente')

    docentes = [
        {'nombre': 'Ana Martínez', 'correo': 'ana.martinez@universidad.edu'},
        {'nombre': 'Carlos López', 'correo': 'carlos.lopez@universidad.edu'},
        {'nombre': 'Laura Gómez', 'correo': 'laura.gomez@universidad.edu'},
    ]

    for docente in docentes:
        Docente.objects.update_or_create(
            correo=docente['correo'],
            defaults={'nombre': docente['nombre']}
        )


def revertir_docentes_iniciales(apps, schema_editor):
    Docente = apps.get_model('Base_App', 'Docente')
    correos = [
        'ana.martinez@universidad.edu',
        'carlos.lopez@universidad.edu',
        'laura.gomez@universidad.edu',
    ]
    Docente.objects.filter(correo__in=correos).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('Base_App', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(cargar_docentes_iniciales, revertir_docentes_iniciales),
    ]
