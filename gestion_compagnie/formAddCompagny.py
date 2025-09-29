from django import forms
from Inscription_Connexion.models import Service,Compagnie,Bus

class AddCompagny(forms.ModelForm):
# The above class defines a Meta class with a model attribute set to Service.
    class Meta:
        model = Service
        fields = ['nom_serv', 'cout_serv', 'id_bus', 'date_dep', 'date_arr', 'heure_dep', 'heure_arr', 'lieu_dep', 'lieu_arr']
        labels = {
            'nom_serv': 'Nom du service',
            'cout_serv': 'Coût du service',
            'id_bus': 'Numero de Bus',
            'date_dep': 'Date de depart',
            'date_arr': 'Date d\'arrivee',
            'heure_dep': 'Heure de depart',
            'heure_arr': 'Heure d\'arrivee',
            'lieu_dep': 'Lieu de depart',
            'lieu_arr': 'Lieu d\'arrivee',
            
        }
        
        widgets = {
            'nom_serv': forms.TextInput(attrs={'class': 'form-control'}),
            'cout_serv': forms.NumberInput(attrs={'class': 'form-control'}),
            'id_bus': forms.Select(attrs={'class': 'form-control'}),
            'date_dep': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'date_arr': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'heure_dep': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'heure_arr': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'lieu_dep': forms.TextInput(attrs={'class': 'form-control'}),
            'lieu_arr': forms.TextInput(attrs={'class': 'form-control'}),
        }
        def __init__(self, *args, **kwargs):
            super(AddCompagny, self).__init__(*args, **kwargs)
        # Le queryset sera défini dans la vue
    