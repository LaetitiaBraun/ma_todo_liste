# Importation des outils de Django pour créer des modèles
from django.db import models

# Importation des paramètres du projet
# Permet d'accéder au système de gestion des utilisateurs
from django.conf import settings

# Création d'une classe représentant une tâche
class Task(models.Model):

    # Titre de la tâche : maximum 200 caractères
    title = models.CharField(max_length=200)

    # Description de la tâche : champ facultatif
    description = models.TextField(blank=True)

    # Indique si la tâche est terminée
    # Par défaut, la tâche n'est pas terminée
    completed = models.BooleanField(default=False)

    # Date limite pour accomplir la tâche
    # blank=True : le formulaire peut rester vide
    # null=True : la base de données accepte une date absente
    due_date = models.DateField(blank=True, null=True)

    # Durée estimée de la tâche en minutes
    # Ce champ est facultatif
    duration = models.PositiveIntegerField(blank=True, null=True)

    # Indique si la tâche est archivée
    # Par défaut, la tâche n'est pas archivée
    archived = models.BooleanField(default=False)

    # NOUVEAU : date et heure de création de la tâche
    # Django enregistre automatiquement cette information
    # lors de la création d'une nouvelle tâche
    created_at = models.DateTimeField(auto_now_add=True)

    # NOUVEAU : liste des niveaux de priorité disponibles
    # Le nombre est enregistré dans la base de données
    # Le texte est affiché à l'utilisateur
    PRIORITY_CHOICES = [
        (1, "Basse"),
        (2, "Moyenne"),
        (3, "Haute"),
    ]

    # NOUVEAU : niveau de priorité de la tâche
    # choices : permet de choisir parmi les trois niveaux
    # default=2 : la priorité est moyenne par défaut
    priority = models.PositiveIntegerField(
        choices=PRIORITY_CHOICES,
        default=2
    )

    # Propriétaire de la tâche
    # ForeignKey crée une relation entre la tâche et l'utilisateur
    # AUTH_USER_MODEL désigne le modèle utilisateur de Django
    # CASCADE supprime les tâches si leur propriétaire est supprimé
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    # Permet d'afficher le titre de la tâche
    # plutôt que son identifiant dans l'administration Django
    def __str__(self):
        return self.title