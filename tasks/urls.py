# Importation des outils de gestion des URL
from django.urls import path
from . import views
# Vues de connexion et de déconnexion fournies par Django
from django.contrib.auth import views as auth_views


urlpatterns = [

    # Page d'accueil
    path("", views.home, name="home"),

    # Ajouter une tâche
    path("ajouter/", views.add_task, name="add_task"),

    # Modifier une tâche grâce à son identifiant
    path(
        "modifier/<int:task_id>/",
        views.edit_task,
        name="edit_task"
    ),

    # Supprimer une tâche grâce à son identifiant
    path(
        "supprimer/<int:task_id>/",
        views.delete_task,
        name="delete_task"
    ),

    # Cocher ou décocher une tâche
    path(
        "terminer/<int:task_id>/",
        views.toggle_task,
        name="toggle_task"
    ),

    # Archiver une tâche
    path(
        "archiver/<int:task_id>/",
        views.archive_task,
        name="archive_task"
    ),

    # Afficher la page des archives
    path(
        "archives/",
        views.archives,
        name="archives"
    ),

    # Restaurer une tâche archivée
    path(
        "restaurer/<int:task_id>/",
        views.restore_task,
        name="restore_task"
    ),

    # Page d'inscription
    path(
        "inscription/",
        views.register,
        name="register"
    ),

    # Page de connexion
    # Utilise le système de connexion intégré à Django
    path(
        "connexion/",
        auth_views.LoginView.as_view(
            template_name="tasks/login.html",
            redirect_authenticated_user=True
        ),
        name="login"
    ),

    # Déconnexion de l'utilisateur
    # Utilise le système de déconnexion intégré à Django
    path(
        "deconnexion/",
        auth_views.LogoutView.as_view(),
        name="logout"
    ),

]