from django.contrib import admin
from .models import Voiture


@admin.register(Voiture)
class VoitureAdmin(admin.ModelAdmin):
    list_display = ('marque', 'modele', 'annee', 'prix_jour', 'disponible', 'carburant')
    list_filter = ('disponible', 'carburant', 'transmission', 'marque')
    search_fields = ('marque', 'modele')
    list_editable = ('disponible', 'prix_jour')
