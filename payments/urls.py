from django.urls import path
from . import views

urlpatterns = [
    path('<int:reservation_id>/', views.paiement, name='paiement'),
    path('confirmation/<int:paiement_id>/', views.confirmation_paiement, name='confirmation_paiement'),
    path('historique/', views.historique_paiements, name='historique_paiements'),
]
