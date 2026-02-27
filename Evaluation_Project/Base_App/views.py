from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Docente, Evaluacion
from .forms import FormularioEvaluacion
from django.db.models import Avg

@login_required
def lista_docentes(request):
    docentes = Docente.objects.all()
    return render(request, 'docentes.html', {'docentes': docentes})

@login_required
def evaluar_docente(request, docente_id):
    docente = get_object_or_404(Docente, id=docente_id)
    evaluacion_existente = Evaluacion.objects.filter(estudiante=request.user, docente=docente).first()
    if request.method == 'POST':
        formulario = FormularioEvaluacion(request.POST, instance=evaluacion_existente)
        if formulario.is_valid():
            evaluacion = formulario.save(commit=False)
            evaluacion.estudiante = request.user
            evaluacion.docente = docente
            evaluacion.save()
            return redirect('lista_docentes')
    else:
        formulario = FormularioEvaluacion(instance=evaluacion_existente)

    return render(request, 'evaluar.html', {'formulario': formulario, 'docente': docente})

@login_required
def evaluaciones_docente(request, docente_id):
    docente = get_object_or_404(Docente, id=docente_id)
    evaluaciones = Evaluacion.objects.filter(docente=docente).order_by('-fecha_creacion')
    promedio_calificacion = evaluaciones.aggregate(Avg('calificacion'))['calificacion__avg']
    return render(
        request,
        'evaluaciones.html',
        {
            'docente': docente,
            'evaluaciones': evaluaciones,
            'promedio_calificacion': promedio_calificacion,
        }
    )


def vista_error_csrf(request, reason=""):
    return render(request, 'csrf_error.html', {'reason': reason}, status=403)
