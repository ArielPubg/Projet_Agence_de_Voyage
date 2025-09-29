from django.shortcuts import render
from Inscription_Connexion.models import AgenceClient, Service, Compagnie
from Espace_Client.formRecherche import RechercheForm
from django.contrib import messages

def Accueil(request, id_ins):
    client = AgenceClient.objects.get(id_client=id_ins)
    services=[]
    services_all = list(Service.objects.all()) #tous les services

    compagnie = None

    if request.method == 'POST':
        form = RechercheForm(request.POST)
        if form.is_valid():
            try:
                #  On récupère d'abord les données du formulaire
                nom_compagnie = form.cleaned_data['nom_compagnie']
                nom_service = form.cleaned_data['nom_serv']
                lieu_dep = form.cleaned_data['lieu_dep']
                lieu_arr = form.cleaned_data['lieu_arr']
                date_arr = form.cleaned_data['date_arr']
                date_dep = form.cleaned_data['date_dep']
                heure_dep = form.cleaned_data['heure_dep']
                heure_arr = form.cleaned_data['heure_arr']
                #out_serv = form.cleaned_data['cout_serv']

                #  Si une compagnie est choisie
                if nom_compagnie:
                    messages.success(request, f'Services proposés par {nom_compagnie}')
                    services.clear() #Renitialise la liste a vide
                    compagnie = Compagnie.objects.get(nom=nom_compagnie)
                    services_qs = Service.objects.filter(
                        id_comp = compagnie.id_comp,
                        nom_serv = nom_service,
                        lieu_dep = lieu_dep,
                        lieu_arr = lieu_arr,
                        date_arr = date_arr,
                        heure_arr = heure_arr,
                        date_dep = date_arr,
                       # cout_serv = cout_serv
                    )
                else:
                    messages.success(request, 'Services proposés par toutes les compagnies')
                    services = list(Service.objects.all())

                # Vérification des résultats
                if services_qs.exists():
                    messages.success(request, 'Services trouvés')
                    services = list(services_qs)
                else:
                    services.clear()
                    messages.error(request, 'Aucun service trouvé')

            except Exception as e:
                print(f'ERREUR : {str(e)}')
                messages.error(request, 'Une erreur est survenue lors de la recherche')
        else:
            messages.error(request, 'Formulaire invalide')
    else:
        #En methode get Afficher toutes les compagnies
       # messages.success(request, 'Services proposés par toutes les compagnies')
       

        form = RechercheForm()

    return render(request, 'Accueil.html', {
        'client': client,
        'services': services,
        'compagnie': compagnie,
        'form': form,
        'services_all':services_all,
    })
