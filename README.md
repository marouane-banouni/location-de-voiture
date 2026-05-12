# 🚗 Plateforme de Location de Voitures

Bienvenue sur la **Plateforme de Location de Voitures**, une application web moderne et complète développée avec Django pour la gestion intégrale de la location de véhicules.

## 🌟 Caractéristiques Principales

- **Gestion des Utilisateurs** : Système de comptes personnalisé avec profils utilisateurs et administrateurs.
- **Catalogue de Véhicules** : Affichage détaillé des voitures avec informations techniques (marque, modèle, année, prix par jour, type de carburant, transmission, nombre de places et disponibilité).
- **Système de Réservations** : Processus intuitif pour réserver des véhicules selon des dates spécifiques.
- **Paiements Sécurisés** : Intégration de **Stripe** pour traiter les paiements en toute sécurité.
- **Tableau de Bord Administrateur** : Dashboard avancé pour la gestion de la flotte, des réservations et des utilisateurs.
- **Chatbot Intelligent** : Assistant virtuel propulsé par **Groq AI** pour répondre aux questions des utilisateurs en temps réel.

## 🛠️ Technologies Utilisées

- **Backend** : Django 5.x (Python)
- **Base de Données** : SQLite3 (développement)
- **Frontend** : HTML5, CSS3, JavaScript (intégration avec les templates Django)
- **Paiements** : Stripe API
- **IA** : Groq Cloud API
- **Localisation** : Configuré pour le français (`fr-fr`) et le fuseau horaire de Casablanca.

## 📂 Structure du Projet

- `accounts/` : Gestion des utilisateurs et authentification personnalisée.
- `cars/` : Logique pour la gestion et l'affichage des véhicules.
- `reservations/` : Système de gestion des réservations.
- `payments/` : Traitement des paiements et facturation.
- `static/` & `media/` : Fichiers statiques (CSS, JS) et fichiers multimédias (photos de voitures, diagrammes).
- `templates/` : Modèles HTML globaux et spécifiques par application.

## 🚀 Installation et Configuration

1. **Cloner le dépôt** :
   ```bash
   git clone <url-du-depot>
   cd <nom-du-repertoire>
   ```

2. **Créer et activer un environnement virtuel** :
   ```bash
   python -m venv venv
   # Sur Windows :
   .\venv\Scripts\activate
   # Sur Linux/Mac :
   source venv/bin/activate
   ```

3. **Installer les dépendances** :
   ```bash
   pip install django stripe requests groq
   ```
   *(Assurez-vous d'avoir installé toutes les bibliothèques nécessaires)*

4. **Configurer les variables d'environnement** :
   Mettez à jour les clés Stripe et Groq dans `carrental/settings.py` (ou utilisez un fichier `.env` si vous préférez).

5. **Appliquer les migrations** :
   ```bash
   python manage.py migrate
   ```

6. **Lancer le serveur** :
   ```bash
   python manage.py runserver
   ```

## 📸 Captures d'écran et Diagrammes

Le projet inclut divers diagrammes d'architecture et captures du système :
- `diagramme.jpeg` : Diagramme général du système.
- `screen 1.jpeg` à `screen 4.jpeg` : Captures de l'interface utilisateur.

---
*Développé dans le cadre d'un projet de plateforme de services de location.*
