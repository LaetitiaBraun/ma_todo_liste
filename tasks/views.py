# Outils Django : affichage, redirection et recherche d'objets
from django.shortcuts import render, redirect, get_object_or_404

# Authentification et inscription des utilisateurs
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm

# Protection des requêtes POST et combinaison des filtres
from django.views.decorators.http import require_POST
from django.db.models import Q

# Modèle et formulaire de l'application
from .models import Task
from .forms import TaskForm


# PAGE D'ACCUEIL
@login_required
def home(request):
    # Récupère les tâches personnelles non archivées
    all_tasks = Task.objects.filter(
        user=request.user,
        archived=False
    ).order_by("-priority")

    # =====================================
    # STATISTIQUES DU TABLEAU DE BORD
    # =====================================

    # Nombre total de tâches
    total_tasks = all_tasks.count()

    # Nombre de tâches terminées
    completed_tasks = all_tasks.filter(completed=True).count()

    # Nombre de tâches restantes
    pending_tasks = total_tasks - completed_tasks

    # Calcule le pourcentage de progression
    if total_tasks > 0:
        progress = round((completed_tasks / total_tasks) * 100)
    else:
        progress = 0

    # =====================================
    # RECHERCHE ET FILTRES
    # =====================================

    # Récupère le texte saisi dans la barre de recherche
    # strip() supprime les espaces inutiles
    search = request.GET.get("search", "").strip()

    # Récupère la priorité sélectionnée
    priority = request.GET.get("priority", "")

    # Récupère le statut sélectionné
    status = request.GET.get("status", "")

    # Commence avec toutes les tâches personnelles
    tasks = all_tasks

    # RECHERCHE PAR TITRE OU DESCRIPTION
    if search:
        tasks = tasks.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search)
        )

    # FILTRE PAR PRIORITÉ
    # Vérifie que la valeur correspond à une priorité autorisée
    if priority in ["1", "2", "3"]:
        tasks = tasks.filter(priority=int(priority))
    else:
        priority = ""

    # FILTRE PAR STATUT
    if status == "completed":
        tasks = tasks.filter(completed=True)
    elif status == "pending":
        tasks = tasks.filter(completed=False)
    else:
        status = ""

    # Compte le nombre de tâches correspondant aux filtres
    filtered_count = tasks.count()

    # Options proposées dans les listes déroulantes
    priority_options = [
        ("", "Toutes les priorités"),
        ("3", "Haute"),
        ("2", "Moyenne"),
        ("1", "Basse"),
    ]

    status_options = [
        ("", "Tous les statuts"),
        ("pending", "À faire"),
        ("completed", "Terminées"),
    ]

    # =====================================
    # DONNÉES ENVOYÉES AU HTML
    # =====================================

    context = {
        "tasks": tasks,
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "progress": progress,
        "search": search,
        "selected_priority": priority,
        "selected_status": status,
        "priority_options": priority_options,
        "status_options": status_options,
        "filtered_count": filtered_count,
    }

    # Affiche la page avec toutes les informations
    return render(request, "tasks/home.html", context)


# PAGE D'AJOUT D'UNE TÂCHE
@login_required
def add_task(request):
    # Vérifie si l'utilisateur a envoyé le formulaire
    if request.method == "POST":
        # Récupère les informations saisies
        form = TaskForm(request.POST)

        # Vérifie que les informations sont valides
        if form.is_valid():
            # Prépare la tâche sans encore l'enregistrer
            task = form.save(commit=False)

            # Attribue la tâche à l'utilisateur connecté
            task.user = request.user

            # Enregistre la tâche dans la base de données
            task.save()

            # Retourne vers la page d'accueil
            return redirect("home")
    else:
        # Si l'utilisateur ouvre simplement la page,
        # affiche un formulaire vide
        form = TaskForm()

    # Envoie le formulaire vers la page HTML
    context = {
        "form": form
    }

    return render(request, "tasks/add_task.html", context)


# MODIFIER UNE TÂCHE
@login_required
def edit_task(request, task_id):
    # Recherche la tâche grâce à son identifiant
    # Vérifie également qu'elle appartient à l'utilisateur connecté
    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    # Vérifie si le formulaire a été envoyé
    if request.method == "POST":
        # instance=task permet de modifier la tâche existante
        # au lieu d'en créer une nouvelle
        form = TaskForm(request.POST, instance=task)

        # Vérifie les informations saisies
        if form.is_valid():
            # Enregistre les modifications
            form.save()

            # Retourne à la page d'accueil
            return redirect("home")
    else:
        # Affiche le formulaire avec les anciennes informations
        form = TaskForm(instance=task)

    # Transmet le formulaire et le mode modification au HTML
    context = {
        "form": form,
        "editing": True
    }

    return render(request, "tasks/add_task.html", context)


# SUPPRIMER UNE TÂCHE
@login_required
@require_POST
def delete_task(request, task_id):
    # Recherche la tâche appartenant à l'utilisateur connecté
    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    # Supprime définitivement la tâche de la base de données
    task.delete()

    # Retourne à la page d'accueil
    return redirect("home")


# COCHER OU DÉCOCHER UNE TÂCHE
@login_required
@require_POST
def toggle_task(request, task_id):
    # Recherche la tâche grâce à son identifiant
    # Vérifie qu'elle appartient à l'utilisateur connecté
    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    # Inverse le statut actuel de la tâche
    # True devient False
    # False devient True
    task.completed = not task.completed

    # Enregistre le nouveau statut dans la base de données
    task.save(update_fields=["completed"])

    # Retourne à la page d'accueil
    return redirect("home")


# ARCHIVER UNE TÂCHE
@login_required
@require_POST
def archive_task(request, task_id):
    # Recherche la tâche de l'utilisateur connecté
    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    # Marque la tâche comme archivée
    task.archived = True

    # Enregistre la modification dans la base de données
    task.save(update_fields=["archived"])

    # Retourne à la page d'accueil
    return redirect("home")


# AFFICHER LES TÂCHES ARCHIVÉES
@login_required
def archives(request):
    # Récupère uniquement les tâches archivées
    # appartenant à l'utilisateur connecté
    tasks = Task.objects.filter(
        user=request.user,
        archived=True
    ).order_by("-created_at")

    # Envoie les tâches archivées vers la page HTML
    return render(request, "tasks/archives.html", {
        "tasks": tasks
    })


# RESTAURER UNE TÂCHE ARCHIVÉE
@login_required
@require_POST
def restore_task(request, task_id):
    # Recherche la tâche appartenant à l'utilisateur
    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    # Retire le statut archivé
    task.archived = False

    # Enregistre la modification
    task.save(update_fields=["archived"])

    # Retourne vers la page des archives
    return redirect("archives")


# INSCRIPTION D'UN NOUVEL UTILISATEUR
def register(request):
    # Si l'utilisateur est déjà connecté,
    # il est redirigé vers sa liste de tâches
    if request.user.is_authenticated:
        return redirect("home")

    # Vérifie si le formulaire a été envoyé
    if request.method == "POST":
        # Récupère les informations saisies
        form = UserCreationForm(request.POST)

        # Vérifie que les informations sont valides
        if form.is_valid():
            # Crée le nouvel utilisateur dans la base de données
            # Django protège le mot de passe par hachage
            form.save()

            # Redirige vers la page de connexion
            return redirect("login")
    else:
        # Affiche un formulaire vide
        form = UserCreationForm()

    # Envoie le formulaire vers la page d'inscription
    return render(request, "tasks/register.html", {
        "form": form
    })