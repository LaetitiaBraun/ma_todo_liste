# Ma ToDo Liste

![Python](https://img.shields.io/badge/Python-3.14.5-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2.20-092E20?logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Base_de_donn%C3%A9es-003B57?logo=sqlite&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-28%2F28_r%C3%A9ussis-15803D)

**Application web de gestion des tâches personnelles développée dans le cadre de mon travail de fin d'études au CF2M (2026).**

## Présentation et motivation

J'ai choisi de créer une ToDo Liste parce que je trouve cet outil très utile dans la vie de tous les jours, aussi bien pour les petites tâches quotidiennes que pour les projets plus importants. Pour moi, pouvoir organiser mes tâches, les cocher et visualiser ma progression est une source de motivation.

L'application s'adresse à toute personne qui souhaite mieux s'organiser, notamment les étudiants, les travailleurs et les particuliers. Elle permet de centraliser ses tâches dans un espace personnel et de suivre leur réalisation à son rythme.

Ce projet a également pour objectif de mettre en pratique mes connaissances en développement web et de découvrir le fonctionnement du framework Django, de la base de données à l'interface utilisateur.

## Fonctionnalités

### Gestion des comptes

- Inscription, connexion et déconnexion.
- Espace personnel réservé aux utilisateurs authentifiés.
- Accès limité aux tâches appartenant à son propre compte.

### Gestion des tâches

- Ajouter, modifier et supprimer une tâche.
- Renseigner un titre, une description facultative, une date limite et une durée estimée en minutes.
- Définir une priorité basse, moyenne ou haute.
- Trier les tâches par priorité décroissante.
- Marquer une tâche comme terminée ou à faire.
- Archiver une tâche sans la supprimer et la restaurer si nécessaire.

### Tableau de bord et recherche

- Nombre total de tâches actives (non archivées).
- Nombre de tâches à faire et de tâches terminées.
- Barre de progression calculée à partir des tâches terminées.
- Recherche par titre ou description.
- Filtres combinables par priorité et par statut.
- Interface en français, responsive, adaptée aux ordinateurs, tablettes et smartphones.

Les statistiques concernent uniquement les tâches non archivées de l'utilisateur connecté. Elles restent globales lorsque la liste est filtrée.

## Technologies utilisées

| Technologie | Rôle |
| --- | --- |
| Python 3.14.5 | Langage de programmation |
| Django 5.2.20 | Framework web, ORM, authentification et templates |
| HTML5 | Structure des pages |
| CSS3 | Mise en forme et responsive design |
| JavaScript | Envoi du formulaire lors du changement de statut d'une tâche |
| SQLite | Stockage local des données |
| python-dotenv 1.2.4 | Chargement des variables d'environnement |
| Git et GitHub | Versionnement et partage du projet |
| Visual Studio Code | Éditeur de code utilisé pendant le développement |

Les dépendances Python et leurs versions sont définies dans `requirements.txt`.

## Installation en local

### Prérequis

- Python 3.14.5 (version utilisée pour le développement).
- pip, le gestionnaire de paquets Python.
- Git, pour cloner le dépôt, ou une copie téléchargée du code source.
- Un navigateur web.

### 1. Récupérer le projet

Nom de dépôt prévu : `ma_todo_liste`. L'adresse ci-dessous devra être confirmée après la publication sur GitHub.

```bash
git clone https://github.com/LaetitiaBraun/ma_todo_liste.git
cd ma_todo_liste
```

Si le code a été téléchargé sous forme d'archive, l'extraire et ouvrir un terminal dans le dossier contenant `manage.py`.

### 2. Créer et activer un environnement virtuel

```bash
python -m venv .venv
```

Sous Windows (PowerShell) :

```powershell
.\.venv\Scripts\Activate.ps1
```

Sous Linux ou macOS :

```bash
source .venv/bin/activate
```

Sur un système où Python 3 est accessible via `python3`, utiliser `python3 -m venv .venv` pour créer l'environnement.

### 3. Installer les dépendances

```bash
python -m pip install -r requirements.txt
```

### 4. Configurer les variables d'environnement

Créer un fichier `.env` à partir du fichier `.env.example`.

Sous Windows (PowerShell) :

```powershell
Copy-Item .env.example .env
```

Sous Linux ou macOS :

```bash
cp .env.example .env
```

Générer une nouvelle clé secrète personnelle :

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Ouvrir `.env` et remplacer `VOTRE_CLE_SECRETE` par la valeur générée :

```dotenv
SECRET_KEY=VOTRE_CLE_SECRETE
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

> Le fichier `.env` est privé. Il ne doit jamais être publié ni partagé. Le fichier `.env.example` est uniquement un modèle de configuration. Le mode DEBUG est destiné au développement local.

### 5. Initialiser la base de données

```bash
python manage.py migrate
python manage.py check
```

Les migrations fournies avec le projet permettent de créer une nouvelle base SQLite, sans récupérer les données personnelles d'un autre utilisateur.

Pour accéder à l'administration Django, il est possible de créer un compte administrateur (facultatif) :

```bash
python manage.py createsuperuser
```

### 6. Démarrer l'application

```bash
python manage.py runserver 8001
```

Ouvrir [http://127.0.0.1:8001/](http://127.0.0.1:8001/) dans un navigateur.

Pour arrêter le serveur, utiliser `Ctrl + C` dans le terminal.

## Utilisation

1. Créer un compte depuis la page d'inscription.
2. Se connecter à son espace personnel.
3. Ajouter une tâche et définir ses informations.
4. Cocher la tâche lorsqu'elle est réalisée.
5. Consulter les statistiques et la barre de progression.
6. Rechercher, filtrer, modifier, supprimer ou archiver ses tâches.
7. Consulter les archives et restaurer une tâche si nécessaire.
8. Se déconnecter en fin d'utilisation.

| Page | Adresse locale |
| --- | --- |
| Accueil | `/` |
| Inscription | `/inscription/` |
| Connexion | `/connexion/` |
| Ajouter une tâche | `/ajouter/` |
| Archives | `/archives/` |
| Administration (compte autorisé) | `/admin/` |

## Architecture et structure du projet

L'application suit l'architecture **MVT (Model – View – Template)** de Django :

- **Model** : définit les données et leur structure dans `models.py`. Chaque tâche est associée à un utilisateur grâce à une clé étrangère (`ForeignKey`). Un utilisateur peut posséder plusieurs tâches.
- **View** : traite les requêtes, applique les règles métier et les permissions, puis transmet les données aux templates ou redirige l'utilisateur.
- **Template** : présente les données dans les pages HTML. Le fichier CSS définit leur apparence.

Le fichier `urls.py` associe les adresses aux vues. Les formulaires Django assurent la validation des informations saisies.

```text
ma_todo_liste/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── tasks/
│   ├── migrations/
│   ├── static/
│   │   └── tasks/
│   │       └── style.css
│   ├── templates/
│   │   └── tasks/
│   │       ├── home.html
│   │       ├── add_task.html
│   │       ├── archives.html
│   │       ├── login.html
│   │       └── register.html
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

Arborescence simplifiée : les fichiers `__init__.py` ne sont pas représentés. Les fichiers locaux `.env`, `db.sqlite3` et le dossier `.venv/` ne doivent pas être versionnés.

## Sécurité

| Protection | Mise en œuvre |
| --- | --- |
| Authentification | Système intégré de Django et hachage des mots de passe |
| Accès aux pages privées | Décorateur `@login_required` |
| Autorisation | Filtrage par `request.user` et vérification du propriétaire de la tâche |
| Protection CSRF | Middleware Django et jetons `{% csrf_token %}` dans les formulaires POST |
| Actions sensibles | Décorateur `@require_POST` pour la suppression, le changement de statut, l'archivage et la restauration |
| Validation | Formulaires Django et méthode `is_valid()` |
| Injections SQL | Requêtes réalisées avec l'ORM Django |
| Injections HTML | Échappement automatique des variables dans les templates |
| Secrets | Variables d'environnement chargées avec `python-dotenv` |
| Fichiers privés | Exclusion via `.gitignore` |

Le projet est configuré pour le développement local en HTTP. Un déploiement public nécessiterait des mesures supplémentaires, notamment HTTPS, `DEBUG=False`, des hôtes autorisés adaptés, des cookies sécurisés et un serveur de production.

## Tests automatisés

L'application utilise `django.test.TestCase` pour tester le modèle, les formulaires, les vues, l'authentification et les permissions. Django utilise une base de données de test distincte de la base locale.

Pour lancer les tests :

```bash
python manage.py test tasks --verbosity 2
```

Résultat obtenu sur mon ordinateur le **9 décembre 2026** :

```text
Ran 28 tests in 16.494s
OK
```

| Catégorie | Tests réussis |
| --- | ---: |
| Modèle | 3/3 |
| Formulaires | 3/3 |
| Vues, statistiques, filtres et sécurité | 17/17 |
| Authentification | 5/5 |
| **Total** | **28/28** |

Ces résultats correspondent aux tests exécutés et ne représentent pas un taux de couverture du code. Des tests manuels complémentaires restent nécessaires pour vérifier le rendu responsive, l'ergonomie et le comportement dans les navigateurs.

## Captures d'écran

Les captures d'écran ci-dessous présentent l'interface actuelle de l'application.
Elles sont enregistrées dans le dossier `screenshots/`.

### Page d'accueil et tableau de bord

![Page d'accueil et tableau de bord](screenshots/accueil-dashboard.webp)

Vue principale de l'application avec les statistiques, la barre de progression, la recherche, les filtres et la liste des tâches.

### Connexion

![Page de connexion](screenshots/connexion.webp)

Page permettant à un utilisateur existant de se connecter à son espace personnel.

### Inscription

![Page d'inscription](screenshots/inscription.webp)

Formulaire de création d'un nouveau compte utilisateur.

### Ajouter une tâche

![Formulaire d'ajout d'une tâche](screenshots/ajout-tache.webp)

Formulaire de création d'une nouvelle tâche avec titre, description, date limite, durée estimée et priorité.

### Modifier une tâche

![Formulaire de modification d'une tâche](screenshots/modification-tache.webp)

Formulaire permettant de modifier une tâche existante.

### Tâche terminée et progression à 100 %

![Exemple de tâche terminée](screenshots/tache-terminee.webp)

Exemple d'affichage lorsqu'une tâche est marquée comme terminée, avec mise à jour automatique des statistiques et de la barre de progression.

### Archives

![Page des archives](screenshots/archives.webp)

Espace dédié aux tâches archivées, avec possibilité de les restaurer.

### Recherche et filtres

![Zone de recherche et filtres](screenshots/recherche-filtres.webp)

Zone permettant de rechercher une tâche et de filtrer l'affichage par priorité et par statut.

### Version mobile responsive

![Version mobile de l'application](screenshots/version-mobile.webp)

Aperçu de l'interface sur smartphone, montrant l'adaptation responsive du tableau de bord.

### Administration Django

![Interface d'administration Django](screenshots/admin-django.png)

Interface d'administration Django utilisée pour gérer les modèles et les données du projet.

### Résultats des tests automatisés

![Résultats des tests automatisés](screenshots/tests-automatises.png)

Capture du terminal montrant la réussite des 28 tests automatisés du projet.

## Limites et perspectives d'amélioration

L'application est actuellement prévue pour une utilisation locale. Elle ne propose pas encore de notifications, de tâches récurrentes ni de calendrier interactif.

Quelques pistes d'évolution possibles :

- Ajouter des notifications avant les échéances.
- Créer des tâches récurrentes et des catégories personnalisées.
- Ajouter une vue calendrier et un mode sombre.
- Exporter les tâches au format CSV ou PDF.
- Préparer un déploiement sécurisé en ligne.

## Ressources techniques

- [Documentation Python](https://docs.python.org/fr/3/)
- [Documentation Django 5.2](https://docs.djangoproject.com/fr/5.2/)
- [Outils de test Django](https://docs.djangoproject.com/fr/5.2/topics/testing/tools/)
- [Checklist de déploiement Django](https://docs.djangoproject.com/fr/5.2/howto/deployment/checklist/)
- [Documentation python-dotenv](https://bbc2.github.io/python-dotenv/)
- [MDN Web Docs](https://developer.mozilla.org/fr/)

## Auteur

**Laetitia Braun**  
Formation : Développeuse web — CF2M  
Travail de fin d'études — 2026  
GitHub : [LaetitiaBraun](https://github.com/LaetitiaBraun)
