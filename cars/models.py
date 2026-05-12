from django.db import models


class Voiture(models.Model):
    marque = models.CharField(max_length=100)
    modele = models.CharField(max_length=100)
    annee = models.PositiveIntegerField()
    prix_jour = models.DecimalField(max_digits=10, decimal_places=2)
    disponible = models.BooleanField(default=True)
    image = models.ImageField(upload_to='voitures/', blank=True, null=True)
    description = models.TextField(blank=True)
    couleur = models.CharField(max_length=50, blank=True)
    carburant = models.CharField(max_length=50, blank=True, choices=[
        ('essence', 'Essence'),
        ('diesel', 'Diesel'),
        ('hybride', 'Hybride'),
        ('electrique', 'Électrique'),
    ])
    transmission = models.CharField(max_length=50, blank=True, choices=[
        ('manuelle', 'Manuelle'),
        ('automatique', 'Automatique'),
    ])
    places = models.PositiveIntegerField(default=5)

    class Meta:
        verbose_name = 'Voiture'
        verbose_name_plural = 'Voitures'
        ordering = ['marque', 'modele']

    def __str__(self):
        return f"{self.marque} {self.modele} ({self.annee})"
