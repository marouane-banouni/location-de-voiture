import os
import django
from django.core.files import File

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'carrental.settings')
django.setup()

from cars.models import Voiture

# Mapping of (Marque, Modele) to filename
image_mapping = {
    ('Dacia', 'Duster'): 'dacia duster.jpeg',
    ('Renault', 'Clio'): 'renault clio.jpeg',
    ('Hyundai', 'Tucson'): 'hyundai tucson.jpeg',
    ('Kia', 'Sportage'): 'kia sportage.jpeg',
    ('Mercedes', 'Classe C'): 'mercedes classe c.jpeg',
    ('Peugeot', '208'): 'peugeot 208.jpeg',
    ('Volkswagen', 'Golf'): 'volkswagen golf.jpeg',
    ('Toyota', 'Corolla'): 'toyota corolla.jpeg',
}

media_voitures_path = 'media/voitures/'
if not os.path.exists(media_voitures_path):
    os.makedirs(media_voitures_path)

for (marque, modele), filename in image_mapping.items():
    try:
        voiture = Voiture.objects.get(marque=marque, modele=modele)
        if os.path.exists(filename):
            # Save the image to the model field
            with open(filename, 'rb') as f:
                voiture.image.save(filename, File(f), save=True)
            print(f'[OK] Updated image for {marque} {modele}')
        else:
            print(f'[ERROR] File not found: {filename}')
    except Voiture.DoesNotExist:
        print(f'[SKIP] Voiture not found: {marque} {modele}')
    except Exception as e:
        print(f'[ERROR] Error updating {marque} {modele}: {e}')

print('Finished updating car images.')
