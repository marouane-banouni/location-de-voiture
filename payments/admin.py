from django.contrib import admin
from .models import Paiement


@admin.register(Paiement)
class PaiementAdmin(admin.ModelAdmin):
    list_display = ('pk', 'reservation', 'montant', 'methode', 'statut', 'date', 'transaction_id')
    list_filter = ('statut', 'methode')
    search_fields = ('transaction_id', 'reservation__utilisateur__username')
