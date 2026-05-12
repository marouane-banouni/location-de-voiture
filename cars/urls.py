from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_voitures, name='liste_voitures'),
    path('<int:pk>/', views.detail_voiture, name='detail_voiture'),
    path('ajouter/', views.ajouter_voiture, name='ajouter_voiture'),
    path('<int:pk>/modifier/', views.modifier_voiture, name='modifier_voiture'),
    path('<int:pk>/supprimer/', views.supprimer_voiture, name='supprimer_voiture'),
]
