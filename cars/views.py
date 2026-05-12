from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from .models import Voiture
from .forms import VoitureForm


def liste_voitures(request):
    voitures = Voiture.objects.all()
    marque = request.GET.get('marque', '')
    prix_max = request.GET.get('prix_max', '')
    disponible = request.GET.get('disponible', '')
    carburant = request.GET.get('carburant', '')

    if marque:
        voitures = voitures.filter(marque__icontains=marque)
    if prix_max:
        try:
            voitures = voitures.filter(prix_jour__lte=float(prix_max))
        except ValueError:
            pass
    if disponible == '1':
        voitures = voitures.filter(disponible=True)
    if carburant:
        voitures = voitures.filter(carburant=carburant)

    marques = Voiture.objects.values_list('marque', flat=True).distinct().order_by('marque')
    context = {
        'voitures': voitures,
        'marques': marques,
        'filtre_marque': marque,
        'filtre_prix_max': prix_max,
        'filtre_disponible': disponible,
        'filtre_carburant': carburant,
    }
    return render(request, 'cars/liste.html', context)


def detail_voiture(request, pk):
    voiture = get_object_or_404(Voiture, pk=pk)
    return render(request, 'cars/detail.html', {'voiture': voiture})


@staff_member_required
def ajouter_voiture(request):
    if request.method == 'POST':
        form = VoitureForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Voiture ajoutée avec succès.')
            return redirect('liste_voitures')
    else:
        form = VoitureForm()
    return render(request, 'cars/form.html', {'form': form, 'titre': 'Ajouter une voiture'})


@staff_member_required
def modifier_voiture(request, pk):
    voiture = get_object_or_404(Voiture, pk=pk)
    if request.method == 'POST':
        form = VoitureForm(request.POST, request.FILES, instance=voiture)
        if form.is_valid():
            form.save()
            messages.success(request, 'Voiture modifiée avec succès.')
            return redirect('detail_voiture', pk=pk)
    else:
        form = VoitureForm(instance=voiture)
    return render(request, 'cars/form.html', {'form': form, 'titre': 'Modifier la voiture', 'voiture': voiture})


@staff_member_required
def supprimer_voiture(request, pk):
    voiture = get_object_or_404(Voiture, pk=pk)
    if request.method == 'POST':
        voiture.delete()
        messages.success(request, 'Voiture supprimée avec succès.')
        return redirect('liste_voitures')
    return render(request, 'cars/confirmer_suppression.html', {'voiture': voiture})
