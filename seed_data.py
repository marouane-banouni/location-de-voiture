"""Script to populate the database with demo data."""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'carrental.settings')
django.setup()

from accounts.models import CustomUser
from cars.models import Voiture
from reservations.models import Reservation, Contrat
from payments.models import Paiement
from django.utils import timezone
from datetime import date, timedelta
from decimal import Decimal
import uuid

# Create superuser
if not CustomUser.objects.filter(username='admin').exists():
    admin = CustomUser.objects.create_superuser(
        username='admin',
        email='admin@autoloc.ma',
        password='admin123',
        first_name='Admin',
        last_name='AutoLoc',
        telephone='+212 5XX-000000',
    )
    print('[OK] Superuser created: admin / admin123')
else:
    admin = CustomUser.objects.get(username='admin')
    print('[OK] Superuser already exists')

# Create test client
if not CustomUser.objects.filter(username='client1').exists():
    client = CustomUser.objects.create_user(
        username='client1',
        email='client@test.ma',
        password='client123',
        first_name='Mohammed',
        last_name='Alaoui',
        telephone='+212 6XX-111111',
    )
    print('[OK] Test client created: client1 / client123')
else:
    client = CustomUser.objects.get(username='client1')
    print('[OK] Test client already exists')

# Create demo cars
cars_data = [
    {'marque': 'Dacia', 'modele': 'Duster', 'annee': 2022, 'prix_jour': Decimal('350'), 'carburant': 'diesel', 'transmission': 'manuelle', 'places': 5, 'couleur': 'Blanc', 'description': 'SUV robuste et économique, idéal pour les routes marocaines. Climatisation, GPS intégré.', 'disponible': True},
    {'marque': 'Renault', 'modele': 'Clio', 'annee': 2023, 'prix_jour': Decimal('280'), 'carburant': 'essence', 'transmission': 'manuelle', 'places': 5, 'couleur': 'Rouge', 'description': 'Citadine polyvalente, parfaite pour la ville. Faible consommation, facile à garer.', 'disponible': True},
    {'marque': 'Volkswagen', 'modele': 'Golf', 'annee': 2022, 'prix_jour': Decimal('450'), 'carburant': 'diesel', 'transmission': 'automatique', 'places': 5, 'couleur': 'Gris', 'description': 'Berline allemande de qualité, confort et performance. Boîte automatique, nombreuses options.', 'disponible': True},
    {'marque': 'Toyota', 'modele': 'Corolla', 'annee': 2023, 'prix_jour': Decimal('400'), 'carburant': 'hybride', 'transmission': 'automatique', 'places': 5, 'couleur': 'Blanc nacré', 'description': 'Hybride économique et écologique. Très faible consommation, fiabilité reconnue.', 'disponible': True},
    {'marque': 'Hyundai', 'modele': 'Tucson', 'annee': 2023, 'prix_jour': Decimal('550'), 'carburant': 'essence', 'transmission': 'automatique', 'places': 5, 'couleur': 'Bleu', 'description': 'SUV élégant avec technologie avancée. Toit panoramique, siège chauffant, caméra 360°.', 'disponible': True},
    {'marque': 'Kia', 'modele': 'Sportage', 'annee': 2022, 'prix_jour': Decimal('500'), 'carburant': 'diesel', 'transmission': 'automatique', 'places': 5, 'couleur': 'Noir', 'description': 'SUV moderne avec un excellent rapport qualité-prix. Espace intérieur généreux.', 'disponible': True},
    {'marque': 'Mercedes', 'modele': 'Classe C', 'annee': 2022, 'prix_jour': Decimal('900'), 'carburant': 'essence', 'transmission': 'automatique', 'places': 5, 'couleur': 'Argent', 'description': 'Berline de luxe allemande. Cuir, climatisation bi-zone, système audio premium, ADAS.', 'disponible': True},
    {'marque': 'Peugeot', 'modele': '208', 'annee': 2023, 'prix_jour': Decimal('300'), 'carburant': 'essence', 'transmission': 'manuelle', 'places': 5, 'couleur': 'Vert', 'description': 'Compacte stylée avec cockpit i-Cockpit unique. Agréable à conduire et économique.', 'disponible': True},
]

for data in cars_data:
    v, created = Voiture.objects.get_or_create(marque=data['marque'], modele=data['modele'], defaults=data)
    if created:
        print(f'[OK] Car created: {v}')

print('\nDemo data loaded successfully!')
print('\n--- LOGIN CREDENTIALS ---')
print('Admin:  admin / admin123')
print('Client: client1 / client123')
print('URL:    http://127.0.0.1:8000/')
