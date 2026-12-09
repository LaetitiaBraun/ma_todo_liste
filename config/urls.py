# Importation de l'administration Django
from django.contrib import admin

# path permet de définir une adresse
# include permet d'inclure les URL d'une application
from django.urls import path, include


urlpatterns = [

    # Adresse de l'administration Django
    path("admin/", admin.site.urls),

    # Redirection vers les URL de l'application tasks
    path("", include("tasks.urls")),

]