from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.conf import settings
from cars.models import Voiture
from reservations.models import Reservation, Contrat
from payments.models import Paiement
from django.db.models import Sum, Count
import json
import http.client
import ssl

SYSTEM_PROMPT = """Tu es un assistant virtuel pour AutoLoc Maroc, une plateforme de location de voitures au Maroc.
Tu aides les clients avec :
- Les informations sur les voitures disponibles (marques, modèles, prix)
- Les réservations (comment réserver, annuler, modifier)
- Le paiement (méthodes acceptées : carte bancaire, PayPal, virement)
- Les tarifs et offres spéciales
- Les conditions de location (permis de conduire, caution, assurance)
- Les agences et horaires d'ouverture
- Toute question générale sur la location de voitures

Tu réponds toujours en français, de manière professionnelle, amicale et concise.
Si une question dépasse tes compétences, propose de contacter le support : contact@autoloc.ma ou +212 5XX-XXXXXX."""


@csrf_exempt
@require_POST
def chatbot_api(request):
    try:
        data = json.loads(request.body)
        messages = data.get('messages', [])
        if not messages:
            return JsonResponse({'error': 'No messages provided'}, status=400)

        # Fetch available cars dynamically
        voitures_disponibles = Voiture.objects.filter(disponible=True)
        if voitures_disponibles.exists():
            cars_info = "\n".join([
                f"- {v.marque} {v.modele} ({v.annee}): {v.prix_jour} MAD/jour (Carburant: {v.carburant}, Transmission: {v.transmission})"
                for v in voitures_disponibles
            ])
            dynamic_prompt = SYSTEM_PROMPT + f"\n\nVoici la liste EXHAUSTIVE des voitures actuellement disponibles sur le site. Tu dois te limiter à proposer UNIQUEMENT ces voitures et aucune autre:\n{cars_info}"
        else:
            dynamic_prompt = SYSTEM_PROMPT + "\n\nActuellement, aucune voiture n'est disponible sur le site. Informe le client de cette situation."

        # Build payload for Groq
        body = json.dumps({
            "model": "llama-3.3-70b-versatile",
            "messages": [{"role": "system", "content": dynamic_prompt}] + messages,
            "max_tokens": 500,
            "temperature": 0.7,
        })

        ctx = ssl.create_default_context()
        conn = http.client.HTTPSConnection("api.groq.com", timeout=15, context=ctx)
        conn.request(
            "POST",
            "/openai/v1/chat/completions",
            body=body,
            headers={
                "Authorization": f"Bearer {settings.GROQ_API_KEY}",
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": "Mozilla/5.0 (compatible; AutoLoc/1.0)",
            }
        )
        resp = conn.getresponse()
        raw = resp.read().decode('utf-8')
        conn.close()

        if resp.status != 200:
            return JsonResponse({'error': f'Groq {resp.status}: {raw}'}, status=502)

        result = json.loads(raw)
        reply = result['choices'][0]['message']['content']
        return JsonResponse({'reply': reply})

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


def home(request):
    voitures_disponibles = Voiture.objects.filter(disponible=True)[:6]
    total_voitures = Voiture.objects.count()
    return render(request, 'home.html', {
        'voitures_disponibles': voitures_disponibles,
        'total_voitures': total_voitures,
    })


@staff_member_required
def dashboard_admin(request):
    stats = {
        'total_voitures': Voiture.objects.count(),
        'voitures_disponibles': Voiture.objects.filter(disponible=True).count(),
        'total_reservations': Reservation.objects.count(),
        'reservations_en_attente': Reservation.objects.filter(statut='en_attente').count(),
        'reservations_confirmees': Reservation.objects.filter(statut='confirme').count(),
        'total_clients': Reservation.objects.values('utilisateur').distinct().count(),
        'revenus_total': Paiement.objects.filter(statut='reussi').aggregate(total=Sum('montant'))['total'] or 0,
        'paiements_recents': Paiement.objects.filter(statut='reussi').select_related('reservation__utilisateur', 'reservation__voiture').order_by('-date')[:5],
        'reservations_recentes': Reservation.objects.select_related('utilisateur', 'voiture').order_by('-date_creation')[:5],
        'contrats_en_attente': Contrat.objects.filter(statut='en_attente').count(),
    }
    return render(request, 'dashboard.html', stats)
