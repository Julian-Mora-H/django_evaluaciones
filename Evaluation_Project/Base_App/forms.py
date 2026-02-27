from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Evaluacion


class FormularioAutenticacion(AuthenticationForm):
    username = forms.CharField(
        label='Usuario',
        widget=forms.TextInput(attrs={'class': 'form-control', 'autofocus': True})
    )
    password = forms.CharField(
        label='Contraseña',
        strip=False,
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )

    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)
        if not hasattr(user, 'estudiante'):
            raise forms.ValidationError(
                "Solo los estudiantes registrados pueden ingresar.",
                code='no_estudiante',
            )

class FormularioEvaluacion(forms.ModelForm):
    class Meta:
        model = Evaluacion
        fields = ['calificacion', 'comentario']
        widgets = {
            'calificacion': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
            'comentario': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def clean_calificacion(self):
        calificacion = self.cleaned_data.get('calificacion')
        if calificacion < 1 or calificacion > 5:
            raise forms.ValidationError("La calificación debe estar entre 1 y 5.")
        return calificacion