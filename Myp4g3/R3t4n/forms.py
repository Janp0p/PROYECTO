from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import Vehiculo


class RegistroForm(UserCreationForm):
    """Formulario de registro para nuevos usuarios normales (no administradores)."""

    email = forms.EmailField(
        required=False,
        label='Correo electrónico (opcional)',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'correo@ejemplo.com',
            'autocomplete': 'email',
        }),
    )

    class Meta:
        model = User
        fields = ('username', 'email')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Nombre de usuario'
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Elige un nombre de usuario',
            'autocomplete': 'username',
        })
        self.fields['password1'].label = 'Contraseña'
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Mínimo 8 caracteres',
            'autocomplete': 'new-password',
        })
        self.fields['password2'].label = 'Confirmar contraseña'
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Repite tu contraseña',
            'autocomplete': 'new-password',
        })

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data.get('email', '')
        user.is_staff = False
        user.is_superuser = False
        if commit:
            user.save()
        return user


class LoginForm(AuthenticationForm):
    """Formulario de inicio de sesión estilizado."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Usuario'
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Tu nombre de usuario',
            'autocomplete': 'username',
        })
        self.fields['password'].label = 'Contraseña'
        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Tu contraseña',
            'autocomplete': 'current-password',
        })


class VehiculoForm(forms.ModelForm):
    """Formulario CRUD para crear y editar registros de Vehiculo (solo admins)."""

    slug = forms.SlugField(
        required=False,
        label='Slug (URL)',
        help_text='Déjalo vacío para generarlo automáticamente desde el nombre.',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'ej. hakuchou-drag',
        }),
    )

    class Meta:
        model = Vehiculo
        fields = [
            'nombre',
            'slug',
            'marca',
            'clase',
            'categoria',
            'emoji',
            'precio',
            'precio_normal',
            'precio_descuento',
            'descuento',
            'velocidad',
            'aceleracion',
            'manejo',
            'frenado',
            'velocidad_kmh',
            'traccion',
            'asientos',
            'personalizable',
            'disponible_en',
            'ranking',
            'en_preventa',
            'descripcion',
        ]
        labels = {
            'nombre': 'Nombre del vehículo',
            'marca': 'Marca / Fabricante',
            'clase': 'Clase',
            'categoria': 'Categoría',
            'emoji': 'Ícono / Emoji',
            'precio': 'Precio en GTA$',
            'precio_normal': 'Precio normal (opcional)',
            'precio_descuento': '¿Tiene descuento?',
            'descuento': 'Porcentaje de descuento (%)',
            'velocidad': 'Velocidad (0-100)',
            'aceleracion': 'Aceleración (0-100)',
            'manejo': 'Manejo (0-100)',
            'frenado': 'Frenado (0-100)',
            'velocidad_kmh': 'Velocidad máxima (km/h)',
            'traccion': 'Tracción',
            'asientos': 'Asientos',
            'personalizable': '¿Es personalizable?',
            'disponible_en': 'Disponible en',
            'ranking': 'Ranking de velocidad',
            'en_preventa': 'Mostrar en preventa',
            'descripcion': 'Descripción',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Western Hakuchou Drag'}),
            'marca': forms.Select(attrs={'class': 'form-control'}),
            'clase': forms.Select(attrs={'class': 'form-control'}),
            'categoria': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Supersport · Dragster'}),
            'emoji': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '🏍️'}),
            'precio': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '976,000'}),
            'precio_normal': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '976,000'}),
            'precio_descuento': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'descuento': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'velocidad': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'aceleracion': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'manejo': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'frenado': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'velocidad_kmh': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '214'}),
            'traccion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'RWD / AWD / 4WD / Hover'}),
            'asientos': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 10}),
            'personalizable': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'disponible_en': forms.TextInput(attrs={'class': 'form-control'}),
            'ranking': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'en_preventa': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }

    def clean(self):
        cleaned = super().clean()
        for stat in ('velocidad', 'aceleracion', 'manejo', 'frenado'):
            val = cleaned.get(stat)
            if val is not None and (val < 0 or val > 100):
                self.add_error(stat, 'El valor debe estar entre 0 y 100.')
        return cleaned
