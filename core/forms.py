from django import forms
from .models import Liga, Time

class LigaForm(forms.ModelForm):
    class Meta:
        model = Liga
        fields = ['name', 'country']
        labels = {
            'name': 'Nome',
            'country': 'País'
        }

class TimeForm(forms.ModelForm):
    class Meta:
        model = Time
        fields = ['name', 'city', 'liga']
        labels = {
            'name': 'Nome',
            'city': 'Cidade',
            'liga': "Liga",
        }