from django import forms
from datetime import date
from django.utils import timezone
from Inscription_Connexion.models import Compagnie, Service

class RechercheForm(forms.Form):
    nom_compagnie = forms.ChoiceField(
        label='Compagnie',
        choices=[(c.nom, c.nom) for c in Compagnie.objects.all()],
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    nom_serv = forms.ChoiceField( 
        label='Service',
        choices=[(s.nom_serv, s.nom_serv) for s in Service.objects.all()],
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    lieu_dep = forms.ChoiceField(
        label='Ville de départ',
        choices=[(s.lieu_dep, s.lieu_dep) for s in Service.objects.all()],
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    lieu_arr = forms.ChoiceField(
        label="Ville d'arrivée",
        choices=[(s.lieu_arr, s.lieu_arr) for s in Service.objects.all()],
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    date_arr = forms.DateField(initial=date.today,widget=forms.SelectDateWidget(attrs={'type':'date','class': 'form-control'}))
    date_dep = forms.DateField(initial=date.today,widget=forms.SelectDateWidget(attrs={'type':'date','class': 'form-control'}))
    heure_dep = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time','class': 'form-control'}))
    heure_arr = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time','class': 'form-control'}) )