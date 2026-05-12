from django.db import models
from django.conf import settings
from cars.models import Voiture
from decimal import Decimal


class Reservation(models.Model):
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('confirme', 'Confirmé'),
        ('annule', 'Annulé'),
        ('termine', 'Terminé'),
    ]

    utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reservations')
    voiture = models.ForeignKey(Voiture, on_delete=models.CASCADE, related_name='reservations')
    date_debut = models.DateField()
    date_fin = models.DateField()
    prix_total = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')
    date_creation = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Réservation'
        verbose_name_plural = 'Réservations'
        ordering = ['-date_creation']

    def __str__(self):
        return f"Réservation #{self.pk} - {self.utilisateur} - {self.voiture}"

    def nombre_jours(self):
        delta = self.date_fin - self.date_debut
        return max(delta.days, 1)

    def calculer_prix(self):
        self.prix_total = Decimal(str(self.nombre_jours())) * self.voiture.prix_jour
        return self.prix_total

    def save(self, *args, **kwargs):
        if not self.prix_total or self.prix_total == Decimal('0.00'):
            self.calculer_prix()
        super().save(*args, **kwargs)


class Contrat(models.Model):
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('valide', 'Validé'),
        ('refuse', 'Refusé'),
        ('termine', 'Terminé'),
    ]

    reservation = models.OneToOneField(Reservation, on_delete=models.CASCADE, related_name='contrat')
    date_validation = models.DateTimeField(null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')
    notes_admin = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Contrat'
        verbose_name_plural = 'Contrats'

    def __str__(self):
        return f"Contrat #{self.pk} - {self.reservation}"
