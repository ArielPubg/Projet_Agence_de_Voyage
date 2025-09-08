"""
URL configuration for agence_voyage project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from Inscription_Connexion.views import inscription,connexion,informations,compConnexion,compInscription,accueilComp
from Espace_Client.views import Accueil

urlpatterns = [
    path('admin/', admin.site.urls),
    path('inscription/',inscription,name='inscription'),
    path('inscription/informations/<int:u_id>',informations,name='informations'),
    path('',connexion,name='Connexion'),
    path('compConnexion/compInscription/',compInscription,name='compInscription'),
    path('compConnexion/',compConnexion,name='compConnexion'),
    path('accueilComp/<int:comp_id>',accueilComp,name='accueilComp'),
    path('Accueil/<int:id_ins>',Accueil,name='Accueil'),
     path("__reload__/", include("django_browser_reload.urls")),

 
]
from django.conf.urls.static import static
from django.conf import settings
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


