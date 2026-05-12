from django.urls import path
from . import views

urlpatterns = [
    path('reserver/<int:voiture_id>/', views.creer_reservation, name='creer_reservation'),
    path('mes-reservations/', views.mes_reservations, name='mes_reservations'),
    path('<int:pk>/', views.detail_reservation, name='detail_reservation'),
    path('<int:pk>/annuler/', views.annuler_reservation, name='annuler_reservation'),
    path('admin/liste/', views.admin_reservations, name='admin_reservations'),
    path('admin/<int:pk>/contrat/', views.valider_contrat, name='valider_contrat'),
    path('admin/<int:pk>/terminer/', views.terminer_location, name='terminer_location'),
    path('<int:pk>/contrat-pdf/', views.generer_contrat_pdf, name='generer_contrat_pdf'),
]
