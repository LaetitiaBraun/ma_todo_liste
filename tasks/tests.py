# Outils de tests fournis par Django
from django.test import TestCase, Client

# Récupère le modèle utilisateur de Django
from django.contrib.auth import get_user_model

# Permet de retrouver une URL grâce à son nom
from django.urls import reverse

# Importation du modèle et du formulaire de tâches
from .models import Task
from .forms import TaskForm

# Permet de manipuler les dates
from datetime import date

# Récupère le modèle utilisateur utilisé par le projet
User = get_user_model()

# =====================================
# TESTS DU MODÈLE TASK
# =====================================

class TaskModelTests(TestCase):

    # Préparation effectuée avant chaque test
    def setUp(self):

        # Création d'un utilisateur fictif
        self.user = User.objects.create_user(
            username="utilisateur_test",
            password="Exemple!7294"
        )

        # Création d'une tâche de test
        self.task = Task.objects.create(
            title="Faire les courses",
            description="Acheter du pain",
            user=self.user
        )

    # Vérifie les informations enregistrées
    def test_creation_task(self):

        self.assertEqual(
            self.task.title,
            "Faire les courses"
        )

        self.assertEqual(
            self.task.user,
            self.user
        )

    # Vérifie les valeurs par défaut
    def test_default_values(self):

        # La tâche ne doit pas être terminée
        self.assertFalse(self.task.completed)

        # La tâche ne doit pas être archivée
        self.assertFalse(self.task.archived)

        # La priorité doit être moyenne
        self.assertEqual(self.task.priority, 2)

    # Vérifie la représentation textuelle de la tâche
    def test_task_str(self):

        self.assertEqual(
            str(self.task),
            "Faire les courses"
        )

# =====================================
# TESTS DU FORMULAIRE DE TÂCHES
# =====================================

class TaskFormTests(TestCase):

    # Vérifie qu'un formulaire correct est accepté
    def test_valid_form(self):

        form = TaskForm(data={
            "title": "Réviser Django",
            "description": "Revoir les modèles",
            "due_date": "2026-12-15",
            "duration": 60,
            "priority": 3
        })

        # Le formulaire doit être valide
        self.assertTrue(form.is_valid())

    # Vérifie que le titre est obligatoire
    def test_missing_title(self):

        form = TaskForm(data={
            "title": "",
            "priority": 2
        })

        # Le formulaire doit être refusé
        self.assertFalse(form.is_valid())

        # Une erreur doit concerner le titre
        self.assertIn("title", form.errors)

    # Vérifie qu'une durée négative est refusée
    def test_negative_duration(self):

        form = TaskForm(data={
            "title": "Réviser Python",
            "duration": -30,
            "priority": 2
        })

        self.assertFalse(form.is_valid())

        # Vérifie la présence d'une erreur de durée
        self.assertIn("duration", form.errors)

# =====================================
# TESTS DES VUES DE L'APPLICATION
# =====================================

class TaskViewTests(TestCase):

    # Préparation avant chaque test
    def setUp(self):

        # Création du premier utilisateur
        self.user = User.objects.create_user(
            username="alice_test",
            password="Exemple!7294"
        )

        # Création d'un deuxième utilisateur
        self.other_user = User.objects.create_user(
            username="bob_test",
            password="Exemple!8362"
        )

        # Tâche appartenant au premier utilisateur
        self.task = Task.objects.create(
            title="Faire les courses",
            description="Acheter du pain",
            priority=2,
            user=self.user
        )

        # Tâche appartenant au deuxième utilisateur
        self.other_task = Task.objects.create(
            title="Tâche privée de Bob",
            user=self.other_user
        )

        # Simule la connexion du premier utilisateur
        self.client.force_login(self.user)

            # Vérifie que la page d'accueil est accessible
    def test_home(self):

        # Simule l'ouverture de la page
        response = self.client.get(reverse("home"))

        # Vérifie que la page répond correctement
        self.assertEqual(response.status_code, 200)

        # Vérifie le template utilisé
        self.assertTemplateUsed(
            response,
            "tasks/home.html"
        )

    # Vérifie l'ajout d'une nouvelle tâche
    def test_add_task(self):

        # Envoie les informations du formulaire
        response = self.client.post(
            reverse("add_task"),
            {
                "title": "Réviser Python",
                "description": "Revoir les fonctions",
                "due_date": "2026-12-15",
                "duration": 45,
                "priority": 3
            }
        )

        # Vérifie la redirection vers l'accueil
        self.assertRedirects(
            response,
            reverse("home")
        )

        # Récupère la nouvelle tâche enregistrée
        task = Task.objects.get(
            title="Réviser Python",
            user=self.user
        )

        # Vérifie les données enregistrées
        self.assertEqual(task.duration, 45)
        self.assertEqual(task.priority, 3)
        self.assertEqual(task.due_date, date(2026, 12, 15))

    # Vérifie la modification d'une tâche
    def test_edit_task(self):

        response = self.client.post(
            reverse("edit_task", args=[self.task.pk]),
            {
                "title": "Faire les courses demain",
                "description": "Acheter des légumes",
                "priority": 3
            }
        )

        # Recharge les données depuis la base
        self.task.refresh_from_db()

        # Vérifie les modifications enregistrées
        self.assertEqual(
            self.task.title,
            "Faire les courses demain"
        )

        self.assertEqual(self.task.priority, 3)

        self.assertRedirects(response, reverse("home"))

    # Vérifie la suppression d'une tâche
    def test_delete_task(self):

        # Envoie une demande de suppression
        response = self.client.post(
            reverse("delete_task", args=[self.task.pk])
        )

        # Vérifie que la tâche n'existe plus
        self.assertFalse(
            Task.objects.filter(pk=self.task.pk).exists()
        )

        self.assertRedirects(response, reverse("home"))

    # Vérifie que la tâche peut être terminée
    def test_toggle_task(self):

        # Change le statut de la tâche
        self.client.post(
            reverse("toggle_task", args=[self.task.pk])
        )

        # Recharge la tâche depuis la base
        self.task.refresh_from_db()

        # La tâche doit être terminée
        self.assertTrue(self.task.completed)

        # Clique une deuxième fois sur la case
        self.client.post(
            reverse("toggle_task", args=[self.task.pk])
        )

        self.task.refresh_from_db()

        # La tâche doit redevenir non terminée
        self.assertFalse(self.task.completed)

    # Vérifie l'archivage d'une tâche
    def test_archive_task(self):

        self.client.post(
            reverse("archive_task", args=[self.task.pk])
        )

        self.task.refresh_from_db()

        # La tâche doit être archivée
        self.assertTrue(self.task.archived)

        # La tâche ne doit plus apparaître à l'accueil
        response = self.client.get(reverse("home"))

        self.assertNotIn(
            self.task,
            response.context["tasks"]
        )

        # Elle doit apparaître dans les archives
        response = self.client.get(reverse("archives"))

        self.assertIn(
            self.task,
            response.context["tasks"]
        )

    # Vérifie la restauration d'une tâche archivée
    def test_restore_task(self):

        # Archive d'abord la tâche
        self.task.archived = True
        self.task.save()

        # Demande sa restauration
        response = self.client.post(
            reverse("restore_task", args=[self.task.pk])
        )

        self.task.refresh_from_db()

        # La tâche ne doit plus être archivée
        self.assertFalse(self.task.archived)

        # Vérifie la redirection vers les archives
        self.assertRedirects(
            response,
            reverse("archives")
        )


    # Vérifie les statistiques du tableau de bord
    def test_statistics(self):

        # Crée une deuxième tâche pour l'utilisateur
        Task.objects.create(
            title="Lire un livre",
            completed=True,
            user=self.user
        )

        # Ouvre la page d'accueil
        response = self.client.get(reverse("home"))

        # Vérifie le nombre total de tâches
        self.assertEqual(
            response.context["total_tasks"], 2
        )

        # Vérifie le nombre de tâches terminées
        self.assertEqual(
            response.context["completed_tasks"], 1
        )

        # Vérifie le nombre de tâches restantes
        self.assertEqual(
            response.context["pending_tasks"], 1
        )

        # Une tâche terminée sur deux donne 50 %
        self.assertEqual(
            response.context["progress"], 50
        )

    # Vérifie la progression lorsqu'il n'y a aucune tâche
    def test_empty_statistics(self):

        # Supprime uniquement les tâches de test
        # appartenant à l'utilisateur fictif
        Task.objects.filter(user=self.user).delete()

        response = self.client.get(reverse("home"))

        # Vérifie l'absence de division par zéro
        self.assertEqual(
            response.context["total_tasks"], 0
        )

        self.assertEqual(
            response.context["progress"], 0
        )


    # Vérifie la recherche par titre
    def test_search(self):

        response = self.client.get(
            reverse("home"),
            {"search": "courses"}
        )

        # La tâche recherchée doit être présente
        self.assertIn(
            self.task,
            response.context["tasks"]
        )

        self.assertEqual(
            response.context["filtered_count"], 1
        )

    # Vérifie le filtre par priorité
    def test_priority_filter(self):

        response = self.client.get(
            reverse("home"),
            {"priority": "3"}
        )

        # Notre tâche possède une priorité moyenne
        # Elle ne doit donc pas apparaître
        self.assertNotIn(
            self.task,
            response.context["tasks"]
        )

    # Vérifie le filtre par statut
    def test_status_filter(self):

        self.task.completed = True
        self.task.save()

        response = self.client.get(
            reverse("home"),
            {"status": "completed"}
        )

        # La tâche terminée doit apparaître
        self.assertIn(
            self.task,
            response.context["tasks"]
        )

    # Vérifie que les tâches des autres restent privées
    def test_task_privacy(self):

        response = self.client.get(reverse("home"))

        # La tâche personnelle doit être visible
        self.assertIn(
            self.task,
            response.context["tasks"]
        )

        # La tâche de l'autre utilisateur doit être cachée
        self.assertNotIn(
            self.other_task,
            response.context["tasks"]
        )

    # Vérifie les permissions de modification
    def test_cannot_edit_other_task(self):

        # Tente de modifier directement la tâche de Bob
        response = self.client.post(
            reverse(
                "edit_task",
                args=[self.other_task.pk]
            ),
            {
                "title": "Modification interdite",
                "priority": 3
            }
        )

        # Django doit refuser l'accès avec une erreur 404
        self.assertEqual(response.status_code, 404)

        self.other_task.refresh_from_db()

        # Vérifie que la tâche originale est intacte
        self.assertEqual(
            self.other_task.title,
            "Tâche privée de Bob"
        )

    # Vérifie les permissions de suppression
    def test_cannot_delete_other_task(self):

        response = self.client.post(
            reverse(
                "delete_task",
                args=[self.other_task.pk]
            )
        )

        # La suppression doit être refusée
        self.assertEqual(response.status_code, 404)

        # La tâche doit toujours exister
        self.assertTrue(
            Task.objects.filter(
                pk=self.other_task.pk
            ).exists()
        )

    # Vérifie qu'une requête GET ne peut pas supprimer
    def test_delete_requires_post(self):

        response = self.client.get(
            reverse("delete_task", args=[self.task.pk])
        )

        # 405 signifie que la méthode HTTP est interdite
        self.assertEqual(response.status_code, 405)

        # La tâche doit toujours exister
        self.assertTrue(
            Task.objects.filter(pk=self.task.pk).exists()
        )

    # Vérifie la protection contre les attaques CSRF
    def test_csrf_protection(self):

        # Crée un client avec la protection CSRF activée
        csrf_client = Client(enforce_csrf_checks=True)

        # Connecte l'utilisateur fictif
        csrf_client.force_login(self.user)

        # Envoie une requête POST sans jeton CSRF
        response = csrf_client.post(
            reverse("delete_task", args=[self.task.pk])
        )

        # Django doit refuser la requête
        self.assertEqual(response.status_code, 403)

        # La tâche ne doit pas avoir été supprimée
        self.assertTrue(
            Task.objects.filter(pk=self.task.pk).exists()
        )


# =====================================
# TESTS DE L'AUTHENTIFICATION
# =====================================

class AuthenticationTests(TestCase):

    # Prépare un compte fictif
    def setUp(self):

        self.user = User.objects.create_user(
            username="alice_test",
            password="Exemple!7294"
        )

    # Vérifie qu'un visiteur doit se connecter
    def test_login_required(self):

        response = self.client.get(reverse("home"))

        # Vérifie la redirection vers la connexion
        self.assertRedirects(
            response,
            reverse("login") + "?next=/"
        )

    # Vérifie la création d'un nouveau compte
    def test_registration(self):

        response = self.client.post(
            reverse("register"),
            {
                "username": "nouveau_test",
                "password1": "Livre!Nuage7294",
                "password2": "Livre!Nuage7294"
            }
        )

        # Vérifie que le compte existe
        self.assertTrue(
            User.objects.filter(
                username="nouveau_test"
            ).exists()
        )

        # Vérifie le hachage du mot de passe
        new_user = User.objects.get(
            username="nouveau_test"
        )

        self.assertNotEqual(
            new_user.password,
            "Livre!Nuage7294"
        )

        self.assertTrue(
            new_user.check_password("Livre!Nuage7294")
        )

        self.assertRedirects(response, reverse("login"))

    # Vérifie la connexion avec le bon mot de passe
    def test_login(self):

        response = self.client.post(
            reverse("login"),
            {
                "username": "alice_test",
                "password": "Exemple!7294"
            }
        )

        self.assertRedirects(response, reverse("home"))

        # Vérifie que l'utilisateur est connecté
        response = self.client.get(reverse("home"))

        self.assertTrue(
            response.wsgi_request.user.is_authenticated
        )

    # Vérifie qu'un mauvais mot de passe est refusé
    def test_invalid_login(self):

        response = self.client.post(
            reverse("login"),
            {
                "username": "alice_test",
                "password": "MauvaisMotDePasse"
            }
        )

        # Le formulaire de connexion reste affiché
        self.assertEqual(response.status_code, 200)

        # L'utilisateur ne doit pas être connecté
        self.assertFalse(
            response.wsgi_request.user.is_authenticated
        )

    # Vérifie la déconnexion
    def test_logout(self):

        # Simule une connexion
        self.client.force_login(self.user)

        # Demande la déconnexion
        response = self.client.post(reverse("logout"))

        self.assertRedirects(response, reverse("login"))

        # Tente de revenir à l'accueil
        response = self.client.get(reverse("home"))

        # L'accès doit de nouveau être protégé
        self.assertRedirects(
            response,
            reverse("login") + "?next=/"
        )