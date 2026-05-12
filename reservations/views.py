from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.utils import timezone
from cars.models import Voiture
from .models import Reservation, Contrat
from .forms import ReservationForm
from decimal import Decimal
from django.template.loader import get_template
from xhtml2pdf import pisa
import io


@login_required
def creer_reservation(request, voiture_id):
    voiture = get_object_or_404(Voiture, pk=voiture_id, disponible=True)
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.utilisateur = request.user
            reservation.voiture = voiture
            reservation.calculer_prix()
            reservation.save()
            Contrat.objects.create(reservation=reservation)
            messages.success(request, f'Réservation créée avec succès ! Montant : {reservation.prix_total} MAD')
            return redirect('paiement', reservation_id=reservation.pk)
    else:
        form = ReservationForm()
    return render(request, 'reservations/creer.html', {'form': form, 'voiture': voiture})


@login_required
def mes_reservations(request):
    reservations = request.user.reservations.select_related('voiture', 'contrat', 'paiement').order_by('-date_creation')
    return render(request, 'reservations/mes_reservations.html', {'reservations': reservations})


@login_required
def detail_reservation(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk, utilisateur=request.user)
    return render(request, 'reservations/detail.html', {'reservation': reservation})


@login_required
def annuler_reservation(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk, utilisateur=request.user)
    if reservation.statut in ('en_attente', 'confirme'):
        if request.method == 'POST':
            reservation.statut = 'annule'
            reservation.save()
            if hasattr(reservation, 'contrat'):
                reservation.contrat.statut = 'refuse'
                reservation.contrat.save()
            messages.success(request, 'Réservation annulée.')
            return redirect('mes_reservations')
        return render(request, 'reservations/annuler.html', {'reservation': reservation})
    messages.error(request, 'Cette réservation ne peut pas être annulée.')
    return redirect('mes_reservations')


# Admin views
@staff_member_required
def admin_reservations(request):
    reservations = Reservation.objects.select_related('utilisateur', 'voiture', 'contrat').order_by('-date_creation')
    statut = request.GET.get('statut', '')
    if statut:
        reservations = reservations.filter(statut=statut)
    return render(request, 'reservations/admin_liste.html', {'reservations': reservations, 'statut': statut})


@staff_member_required
def valider_contrat(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    contrat = get_object_or_404(Contrat, reservation=reservation)
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'valider':
            contrat.statut = 'valide'
            reservation.statut = 'confirme'
            reservation.voiture.disponible = False
            reservation.voiture.save()
        elif action == 'refuser':
            contrat.statut = 'refuse'
            reservation.statut = 'annule'
        contrat.date_validation = timezone.now()
        contrat.notes_admin = request.POST.get('notes_admin', '')
        contrat.save()
        reservation.save()
        messages.success(request, f'Contrat {contrat.get_statut_display()}.')
        return redirect('admin_reservations')
    return render(request, 'reservations/valider_contrat.html', {'reservation': reservation, 'contrat': contrat})


@staff_member_required
def terminer_location(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    if request.method == 'POST':
        reservation.statut = 'termine'
        reservation.voiture.disponible = True
        reservation.voiture.save()
        reservation.save()
        if hasattr(reservation, 'contrat'):
            reservation.contrat.statut = 'termine'
            reservation.contrat.save()
        messages.success(request, 'Location terminée. Véhicule remis en disponibilité.')
        return redirect('admin_reservations')
    return render(request, 'reservations/terminer.html', {'reservation': reservation})


@login_required
def generer_contrat_pdf(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    
    # Check if user is the owner or staff
    if not reservation.utilisateur == request.user and not request.user.is_staff:
        messages.error(request, "Vous n'avez pas l'autorisation d'accéder à ce contrat.")
        return redirect('mes_reservations')
        
    template_path = 'reservations/contrat_pdf.html'
    context = {
        'reservation': reservation,
        'today': timezone.now(),
    }
    
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="contrat_location_{reservation.pk}.pdf"'
    
    template = get_template(template_path)
    html = template.render(context)
    
    result = io.BytesIO()
    pdf = pisa.pisaDocument(io.BytesIO(html.encode("UTF-8")), result)
    
    if not pdf.err:
        return HttpResponse(result.getvalue(), content_type='application/pdf')
    
    messages.error(request, "Erreur lors de la génération du contrat PDF.")
    return redirect('detail_reservation', pk=pk)
