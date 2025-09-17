# ROXANA API

**Roxana** est une API RESTful développée pour centraliser la gestion de diverses ressources d'une entité (entreprise, institution ou organisation). Elle offre une architecture extensible, inspirée des systèmes ERP comme **Odoo**, pour intégrer facilement de nouveaux modules fonctionnels selon les besoins métier.

Une partie **chatbot** est également intégrée pour répondre aux questions sur l’API, son installation et ses fonctionnalités.

---

## 🎯 Objectif du projet

Fournir une **API robuste, modulaire et sécurisée** permettant de gérer toutes les composantes d’une entité via des endpoints normalisés. Roxana vise à simplifier l’intégration avec des interfaces front-end, des applications mobiles ou des systèmes externes.

Le **chatbot Roxana** permet de :

* Répondre aux questions sur l’installation et l’utilisation de l’API.
* Fournir des informations sur les modules et endpoints disponibles.
* Servir d’aide interactive pour les développeurs.

---

## ⚙️ Fonctionnalités principales

* 🔐 **Authentification & autorisation**

  * JWT, OAuth2 (optionnel)
  * Gestion des rôles et permissions

* 🧑‍💼 **Gestion des utilisateurs**

  * Création, mise à jour, désactivation
  * Affectation de rôles

* 🧾 **Gestion des ressources**

  * Ressources humaines
  * Projets & tâches
  * Stocks & matériels
  * Finances (facturation, paiements, etc.)

* 📡 **API RESTful**

  * Endpoints clairs et versionnés
  * Format JSON standardisé

* 📊 **Logs & statistiques**

  * Journalisation des actions
  * Suivi des accès et métriques

* 💬 **Chatbot intégré**

  * Répond aux questions fréquentes
  * Accessible via `/api/chatbot/chat/`
  * Extensible pour intégrer GPT ou Vertex AI

---

## 🏗️ Architecture

* **Langage** : Python
* **Framework** : Django REST Framework
* **Base de données** : PostgreSQL
* **Authentification** : JWT (djangorestframework-simplejwt)
* **Déploiement** : Docker / Nginx / Gunicorn (optionnel)

---

## 🚀 Installation rapide

### Prérequis

* Python 3.10+
* Mariadb
* pip / virtualenv
* (Optionnel) Docker & Docker Compose

### Étapes

```bash
# Cloner le dépôt
git clone https://github.com/NerkaLy/GeminiBot.git
cd GeminiBot

# Créer l’environnement virtuel
python -m venv env
source env/bin/activate

# Installer les dépendances
pip install -r requirements.txt

# Configurer la base de données dans .env ou settings.py

# Appliquer les migrations
python manage.py migrate

# Lancer le serveur de développement
python manage.py runserver
```

---

## 🧪 Utilisation du chatbot

### Endpoint

```
POST /api/chatbot/ask/
```

### Exemple de requête

```bash
curl -X POST http://localhost:8000/api/chatbot/ask/ \
-H "Content-Type: application/json" \
-d '{"question": "Comment installer Roxana ?"}'
```

### Exemple de réponse

```json
{
  "answer": "Clonez le dépôt, créez un virtualenv, installez les dépendances et lancez les migrations."
}
```

Le chatbot peut être étendu pour répondre à toutes les questions de la documentation.

---

## 🔧 Structure du projet

```
roxana-api/
├── accounts/                  # Modules de gestion (users, hr, stock, etc.)
├── contacts/  
├── chat/                      # Paramétrage global, settings, urls
├── documentation/             # Serializers, views, routers
├── chatbot/                   # Module chatbot
├── ressource.md
├── manage.py
└── README.md
```

---

## 🧪 Documentation de l’API

Une documentation interactive Swagger ou Redoc est disponible à :

```
http://localhost:8000/api/docs/
```

---

## 📄 Licence

Ce projet est sous licence **MIT**. Voir le fichier `LICENSE` pour plus d’informations.

---

## 📬 Contact

Pour toute contribution, retour ou demande d’intégration :

📧 [maheninarandrianarisoa@gmail.com](mailto:maheninarandrianarisoa@gmail.com)
📂 GitHub : [https://github.com/NerkaLy/GeminiBot](https://github.com/NerkaLy/GeminiBot)

