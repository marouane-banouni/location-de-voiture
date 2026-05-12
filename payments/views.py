from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from reservations.models import Reservation
from .models import Paiement
import uuid
from datetime import date


# ─── Luhn Algorithm ───────────────────────────────────────────────────────────
def luhn_check(card_number: str) -> bool:
    """Return True if card_number passes the Luhn checksum."""
    digits = [int(d) for d in card_number if d.isdigit()]
    if len(digits) < 13:
        return False
    total = 0
    should_double = False
    for d in reversed(digits):
        if should_double:
            d *= 2
            if d > 9:
                d -= 9
        total += d
        should_double = not should_double
    return total % 10 == 0


# ─── Expiry Validation ────────────────────────────────────────────────────────
def validate_expiry(expiry: str) -> bool:
    """Return True if expiry (MM/YY) is not in the past."""
    try:
        parts = expiry.strip().split('/')
        if len(parts) != 2:
            return False
        month = int(parts[0])
        year  = int('20' + parts[1]) if len(parts[1]) == 2 else int(parts[1])
        if month < 1 or month > 12:
            return False
        today = date.today()
        # Card is valid through the end of the expiry month
        if year > today.year:
            return True
        if year == today.year and month >= today.month:
            return True
        return False
    except (ValueError, IndexError):
        return False


# ─── Payment View ─────────────────────────────────────────────────────────────
@login_required
def paiement(request, reservation_id):
    reservation = get_object_or_404(Reservation, pk=reservation_id, utilisateur=request.user)

    if hasattr(reservation, 'paiement') and reservation.paiement.statut == 'reussi':
        messages.info(request, 'Cette réservation a déjà été payée.')
        return redirect('detail_reservation', pk=reservation_id)

    if request.method == 'POST':
        methode      = request.POST.get('methode', 'carte')
        card_number  = request.POST.get('card_number_raw', '').strip()
        card_expiry  = request.POST.get('card_expiry', '').strip()
        card_cvv     = request.POST.get('card_cvv', '').strip()
        card_name    = request.POST.get('card_name', '').strip()

        # ── Server-side validation ──
        errors = []

        if not luhn_check(card_number):
            errors.append("Numéro de carte invalide (échec de la vérification Luhn).")

        if not validate_expiry(card_expiry):
            errors.append("La carte est expirée ou la date est invalide.")

        if len(card_cvv) < 3:
            errors.append("CVV invalide.")

        if not card_name:
            errors.append("Veuillez saisir le nom du titulaire.")

        if errors:
            for err in errors:
                messages.error(request, err)
            return render(request, 'payments/paiement.html', {'reservation': reservation})

        # ── Process payment ──
        paiement_obj, created = Paiement.objects.get_or_create(
            reservation=reservation,
            defaults={
                'montant': reservation.prix_total,
                'methode': methode,
                'statut':  'en_attente',
            }
        )
        if not created:
            paiement_obj.methode  = methode
            paiement_obj.montant  = reservation.prix_total

        paiement_obj.statut         = 'reussi'
        paiement_obj.transaction_id = str(uuid.uuid4()).upper()[:16]
        paiement_obj.save()

        reservation.statut = 'confirme'
        reservation.save()

        if hasattr(reservation, 'contrat'):
            reservation.contrat.statut = 'valide'
            reservation.contrat.save()

        messages.success(
            request,
            f'Paiement de {reservation.prix_total} MAD effectué avec succès ! '
            f'Transaction: {paiement_obj.transaction_id}'
        )
        return redirect('confirmation_paiement', paiement_id=paiement_obj.pk)

    return render(request, 'payments/paiement.html', {'reservation': reservation})


@login_required
def confirmation_paiement(request, paiement_id):
    paiement_obj = get_object_or_404(Paiement, pk=paiement_id, reservation__utilisateur=request.user)
    return render(request, 'payments/confirmation.html', {'paiement': paiement_obj})


@login_required
def historique_paiements(request):
    paiements = Paiement.objects.filter(
        reservation__utilisateur=request.user
    ).select_related('reservation__voiture').order_by('-date')
    return render(request, 'payments/historique.html', {'paiements': paiements})
