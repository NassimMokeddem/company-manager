# Company Manager

API REST de gestion d'entreprise développée avec Python et FastAPI.

Ce projet permet de gérer les clients, les employés, les projets et les commandes d'une entreprise. On utilise ici une architecture backend structurée, la persistance des données avec SQLAlchemy et les tests automatisés avec pytest.

## Fonctionnalités

### Clients
- Création d'un client
- Consultation de la liste des clients
- Consultation d'un client via son identifiant
- Modification des informations d'un client
- Suppression d'un client
- Vérification de l'unicité de l'adresse email

### Employés
- Création d'un employé
- Consultation de la liste des employés
- Consultation d'un employé via son identifiant
- Modification des informations d'un employé
- Suppression d'un employé
- Vérification de l'unicité de l'adresse email

### Fonctionnalités à venir
- Gestion des projets
- Gestion des commandes
- Affectation des employés aux projets
- Authentification et gestion des permissions
- Pagination et filtres

## Technologies utilisées

- **Python 3.13**
- **FastAPI** — création de l'API REST
- **SQLAlchemy** — ORM et accès à la base de données
- **SQLite** — stockage des données
- **Pydantic** — validation des données
- **Pytest** — tests automatisés
- **Uvicorn** — serveur ASGI
- **Git / GitHub** — gestion du code source

## Architecture du projet

```text
company_manager/
├── app/
│   ├── api/
│   │   └── routes/
│   ├── models/
│   ├── schemas/
│   ├── repositories/
│   ├── services/
│   ├── database.py
│   └── main.py
├── tests/
├── .gitignore
├── requirements.txt
└── README.md
```

### Organisation du code

Le projet suit une séparation des responsabilités :

- **Routes** : réception des requêtes HTTP et gestion des réponses.
- **Services** : application des règles métier.
- **Repositories** : accès aux données et opérations SQLAlchemy.
- **Models** : définition des tables et relations en base de données.
- **Schemas** : validation des données entrantes et sortantes avec Pydantic.
- **Tests** : vérification du comportement de l'API.

## Installation

### 1. Cloner le projet

```bash
git clone https://github.com/NassimMokeddem/company-manager
cd company_manager
```

### 2. Créer un environnement virtuel

Windows PowerShell :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Installer les dépendances

```powershell
python -m pip install -r requirements.txt
```

## Lancer l'application

Depuis la racine du projet :

```powershell
python -m uvicorn app.main:app --reload
```

L'API est accessible à l'adresse :

`http://127.0.0.1:8000`

### Documentation interactive

FastAPI génère automatiquement une documentation interactive :

- Swagger UI : `http://127.0.0.1:8000/docs`
- ReDoc : `http://127.0.0.1:8000/redoc`

## Lancer les tests

Pour exécuter tous les tests :

```powershell
python -m pytest -v
```

Les tests couvrent notamment :
- La validation des données.
- La création et la consultation des ressources.
- La modification et la suppression.
- La gestion des erreurs et des emails en doublon.

## Statut du projet

Projet en cours de développement.

Les fonctionnalités Clients et Employés sont implémentées. Les autres fonctionnalités seront ajoutées progressivement.

## Auteur

Projet personnel réalisé dans le cadre du développement de compétences en backend Python et conception d'API REST.