```markdown
# 🖧 Network Device Tracker

Ce projet Django utilise **Celery**, **Redis**, et **Django REST Framework** pour détecter automatiquement toutes les machines connectées au réseau local (celui où tourne le serveur Django) et les enregistrer dans la base de données toutes les heures. Une API REST permet ensuite de consulter ces données.

---

## 🔧 Technologies utilisées

- Django 4.x
- Django REST Framework
- Celery
- Redis
- Django Celery Beat
- Python 3.10+

---

## 📁 Structure du projet

```

narix/
├── narix/                # Projet Django (settings, celery.py, etc.)
│   ├── **init**.py
│   ├── celery.py
│   ├── settings.py
│   └── ...
├── devices/              # App principale
│   ├── models.py
│   ├── tasks.py
│   ├── views.py
│   ├── serializers.py
│   └── network\_scanner.py
├── manage.py

````

---

## 🚀 Installation

### 1. Cloner le projet

```bash
git clone https://github.com/ton-compte/network-device-tracker.git
cd network-device-tracker
````

### 2. Créer un environnement virtuel

```bash
python -m venv env
source env/bin/activate   # ou env\Scripts\activate sous Windows
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

> Si `requirements.txt` n’existe pas :

```bash
pip install django djangorestframework celery redis django-celery-beat
```

---

## ⚙️ Configuration

### Redis (obligatoire)

Assurez-vous que Redis est installé et lancé :

```bash
# Ubuntu / Debian
sudo apt install redis
sudo service redis start

# macOS
brew install redis
brew services start redis

# Windows
Télécharger depuis : https://github.com/microsoftarchive/redis/releases
```

### Fichier `narix/celery.py`

```python
import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'narix.settings')

app = Celery('narix')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
```

### Fichier `narix/__init__.py`

```python
from .celery import app as celery_app
__all__ = ['celery_app']
```

---

## 🗃️ Modèle `ConnectedDevice`

```python
class ConnectedDevice(models.Model):
    hostname = models.CharField(max_length=255)
    ip_address = models.GenericIPAddressField()
    mac_address = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField()
    detected_at = models.DateTimeField(auto_now_add=True)
```

---

## 📡 Scan réseau

La fonction `scan_network()` effectue un **ping de tous les hôtes du réseau local**, tente de récupérer leur nom d'hôte, et sauvegarde les données dans la base de données.

---

## 🧠 Tâches Celery

Fichier : `devices/tasks.py`

```python
@shared_task
def scan_network_task():
    scan_network()
```

---

## ⏰ Planification automatique

Utilise **Django Celery Beat** pour exécuter `scan_network_task()` toutes les **1 heure**.

```python
from django_celery_beat.models import PeriodicTask, IntervalSchedule
```

La tâche est automatiquement ajoutée lors de `post_migrate` ou via l’interface admin.

---

## 🧪 Lancer le projet

### 1. Appliquer les migrations

```bash
python manage.py migrate
```

### 2. Démarrer le serveur Django

```bash
python manage.py runserver
```

### 3. Démarrer les workers Celery

Dans un terminal :

```bash
celery -A narix worker --loglevel=info
```

Dans un autre terminal :

```bash
celery -A narix beat --loglevel=info
```

---

## 🌐 API REST

URL : `http://localhost:8000/api/devices/`

Exemple de réponse :

```json
[
  {
    "id": 1,
    "hostname": "DESKTOP-123",
    "ip_address": "192.168.1.15",
    "mac_address": null,
    "description": "Hostname: DESKTOP-123\nIP: 192.168.1.15\nScanned at: 2025-07-15T10:30:00Z",
    "detected_at": "2025-07-15T10:30:00Z"
  }
]
```

---

## ✅ À faire

* [ ] Ajouter interface d’administration web
* [ ] Extraire l’adresse MAC via `arp` (optionnel)
* [ ] Authentifier l’API
* [ ] Ajout d’une interface graphique en React ou Vue.js

---

## 📃 Licence

Ce projet est open-source et libre d'utilisation sous licence MIT.

```


