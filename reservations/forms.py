from django import forms
from .models import Reservation
from django.utils import timezone


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ('date_debut', 'date_fin', 'notes')
        widgets = {
            'date_debut': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'date_fin': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }
        labels = {
            'date_debut': 'Date de début',
            'date_fin': 'Date de fin',
            'notes': 'Notes (optionnel)',
        }

    def clean(self):
        cleaned_data = super().clean()
        date_debut = cleaned_data.get('date_debut')
        date_fin = cleaned_data.get('date_fin')
        today = timezone.now().date()

        if date_debut and date_debut < today:
            raise forms.ValidationError('La date de début ne peut pas être dans le passé.')
        if date_debut and date_fin:
            if date_fin <= date_debut:
                raise forms.ValidationError('La date de fin doit être après la date de début.')
        return cleaned_data
