from django import forms
from .models import Filme

class FilmeForm(forms.ModelForm):
    class Meta:
        model = Filme
        fields = ['titulo', 'descricao', 'url_poster', 'sala', 'horario']
        labels = {
            'titulo': 'Título',
            'descricao': 'Descrição',
            'url_poster': 'URL do Pôster',
            'sala': 'Sala',
            'horario': 'Horário',
        }
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Pulp Fiction'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Descreva o enredo do filme...'}),
            'url_poster': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://exemplo.com/poster.jpg'}),
            'sala': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Sala 1'}),
            'horario': forms.TimeInput(attrs={'class': 'form-control', 'placeholder': 'Ex: 19:30', 'type': 'time'}),
        }
