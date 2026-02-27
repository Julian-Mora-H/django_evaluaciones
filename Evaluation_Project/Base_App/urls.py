from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_docentes),
    path('docentes/', views.lista_docentes, name='lista_docentes'),
    path('docentes/<int:docente_id>/evaluar/', views.evaluar_docente, name='evaluar_docente'),
    path('docentes/<int:docente_id>/evaluaciones/', views.evaluaciones_docente, name='evaluaciones_docente'),
]