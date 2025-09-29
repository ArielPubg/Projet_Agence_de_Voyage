from django.shortcuts import render, redirect, get_object_or_404  # Ajouter redirect et get_object_or_404
from Inscription_Connexion.models import Compagnie, Service, Bus
from gestion_compagnie.formAddCompagny import AddCompagny
from django.contrib import messages
from gestion_compagnie.formEnregistrerBus import EnregistrerBus

def dashbord_compagnie(request, comp_id):
    
    compagnie = get_object_or_404(Compagnie, id_comp=comp_id)
    
    # Récupérer les services de cette compagnie
    services = Service.objects.filter(id_comp=compagnie)
    
    # En méthode POST
    if request.method == 'POST':
        formAjouter = request.POST.get('form_ajouter')
        formEng = request.POST.get('bus')
        if formAjouter == 'ajouter':
            form = AddCompagny(request.POST)
            if form.is_valid():
                
                bus = Bus.objects.get(id_bus=form.cleaned_data['id_bus'].id_bus,id_comp= compagnie)
            # CREATION DU SERVICE 
                service = Service.objects.create(
                nom_serv=form.cleaned_data['nom_serv'],
                cout_serv=form.cleaned_data['cout_serv'],
                id_comp=compagnie,
                id_bus=bus,
                date_dep=form.cleaned_data['date_dep'],
                date_arr=form.cleaned_data['date_arr'],
                heure_dep=form.cleaned_data['heure_dep'],
                heure_arr=form.cleaned_data['heure_arr'],
                lieu_dep=form.cleaned_data['lieu_dep'],
                lieu_arr=form.cleaned_data['lieu_arr'],
                ) 
                
                if service:
                    messages.success(request, 'Service ajouté avec succès')
                    return redirect('dashbord_compagnie', comp_id=comp_id)
                else:
                    messages.error(request, 'Service non ajouté')
            else:
            # Si le formulaire n'est pas valide, réafficher le formulaire avec les erreurs
                messages.error(request, 'Veuillez corriger les erreurs ci-dessous')
                for field, errors in form.errors.items():
                    for error in errors:
                        messages.error(request, f"{field}: {error}")
                return redirect('dashbord_compagnie', comp_id=comp_id)
            
            
        # ENREGISTREMENT DES BUS
        elif formEng == 'bus':
            formBus = EnregistrerBus(request.POST)
            if formBus.is_valid():
                try:
                    
                    bus = Bus.objects.create(
                    id_bus = formBus.cleaned_data['id_bus'],    
                    capacite = formBus.cleaned_data['capacite'],
                    id_comp=compagnie,
                    )
                    messages.success(request, 'Bus ajouté avec succès')
                    return redirect('dashbord_compagnie', comp_id=comp_id)
                except Exception as e:
                    messages.error(request, 'Bus non ajouté')
                    return redirect('dashbord_compagnie', comp_id=comp_id)
            else:
                messages.error(request, 'Bus non ajouté')              
                return redirect('dashbord_compagnie', comp_id=comp_id)
        else:
            messages.error(request,"Mehode POST NON TROUVER")
            return redirect('dashbord_compagnie', comp_id=comp_id)
    else:
        # METHODE GET
        form = AddCompagny()
        formBus = EnregistrerBus()
        # Filtrer les bus pour n'afficher que ceux de cette compagnie
        buses = Bus.objects.filter(id_comp=compagnie)
        
        form.fields['id_bus'].choices =[(bus.id_bus, bus.id_bus) for bus in buses] 
        form.fields['id_bus'].label_from_instance = lambda obj: obj.id_bus
        
        #Les services 
        services = Service.objects.filter(id_comp=compagnie)

    
        return render(request, 'dashbord_compagnie.html', {
        'compagnie': compagnie,
        'services': services,
        'form': form,
        'formBus':formBus,
        })