# Importation des outils de création de formulaires
from django import forms

# Importation de notre modèle Task
from .models import Task


# Création d'un formulaire basé sur le modèle Task
class TaskForm(forms.ModelForm):

    # Configuration du formulaire
    class Meta:

        # Indique le modèle utilisé
        model = Task

        # Sélectionne les champs que l'utilisateur peut remplir
        fields = [
            "title",
            "description",
            "due_date",
            "duration",
            "priority",
        ]

        # Personnalise les noms des champs en français
        labels = {
            "title": "Titre de la tâche",
            "description": "Description",
            "due_date": "Date limite",
            "duration": "Durée estimée (en minutes)",
            "priority": "Priorité",
        }

        # Personnalise certains éléments du formulaire
        widgets = {
            # Affiche un calendrier pour choisir la date
            "due_date": forms.DateInput(
                format="%Y-%m-%d",
                attrs={"type": "date"}
            ),

            # Limite la hauteur du champ description
            "description": forms.Textarea(
                attrs={"rows": 4}
            ),
        }