from Inscription_Connexion.models import Bus
from django import forms


class EnregistrerBus(forms.ModelForm):
    class Meta:
        model = Bus
        fields = ['id_bus', 'capacite']
        labels = {
            'id_bus': 'Numero de bus',
            'capacite': 'Capacite',
        }
        widgets = {
            'id_bus': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Numero de bus'}),
            'capacite': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Capacite du bus'}),
        }