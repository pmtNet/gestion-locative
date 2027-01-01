from django import forms
from .models import Paiement

class PaiementForm(forms.ModelForm):
    class Meta:
        model = Paiement
        fields = [
            'numero_quittance',
            'nom_locataire',
            'adresse_bien',
            'periode_debut',
            'periode_fin',
            'loyer_attendu',
            'montant_paye',
            'mode_paiement',
            'date_paiement',
        ]
        widgets = {
            'numero_quittance': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: 0000494'}),
            'nom_locataire': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Mbaye Ndiaye'}),
            'adresse_bien': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Guédiawaye (Cité Sores Extension)'}),
            'periode_debut': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'periode_fin': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'loyer_attendu': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ex: 125000'}),
            'montant_paye': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ex: 125000'}),
            'mode_paiement': forms.Select(attrs={'class': 'form-select'}),
            'date_paiement': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }
