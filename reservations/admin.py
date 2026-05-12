from django.contrib import admin
from .models import Reservation, Contrat


class ContratInline(admin.StackedInline):
    model = Contrat
    extra = 0


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('pk', 'utilisateur', 'voiture', 'date_debut', 'date_fin', 'prix_total', 'statut')
    list_filter = ('statut',)
    search_fields = ('utilisateur__username', 'voiture__marque', 'voiture__modele')
    inlines = [ContratInline]


@admin.register(Contrat)
class ContratAdmin(admin.ModelAdmin):
    list_display = ('pk', 'reservation', 'statut', 'date_validation')
    list_filter = ('statut',)
