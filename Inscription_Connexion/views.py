
from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.template import loader
from Inscription_Connexion.models import AuthUser as auth_user,AgenceClient as client,Compagnie as compagnie
from django import forms
from django.contrib import messages #Pour les messages lors des soumissions
from django.utils import timezone #temps actuel
from django.contrib.auth.hashers import make_password,check_password #pour hasher le mot de passe
from django.contrib.auth import authenticate, login #pour l'authentification
from django.contrib.auth.forms import AuthenticationForm #Authentification du formulaire
import os #pour gerer les chemins
from django.conf import settings#chemin des medias
from Espace_Client.views import Accueil  #espace d'accueil pour les client
from gestion_compagnie.views import dashbord_compagnie


# Create your views here.
class logForm(forms.ModelForm):
    class Meta:
        model=auth_user
        fields=['username','password','first_name','last_name','email']
        labels={
            'username':"nom d'utilisateur",
            'email':'Adresse email',
            'first_name':'Nom ',
            'last_name':'Prenom',
            'password':'mot de passe',
        }
        widgets={'password':forms.PasswordInput(attrs={'class':'form-control','placeholder':'ici votre mot de passe'}),
                 'email':forms.EmailInput(attrs={'class':'form-control','placeholder':'ex:Entrez votre mail'}),
                 'username':forms.TextInput(attrs={'class':'form-control','placeholder':'nom d\'utilisateur'}),
                    'first_name':forms.TextInput(attrs={'class':'form-control','placeholder':'Entrez votre Nom'}),
                    'last_name':forms.TextInput(attrs={'class':'form-control','placeholder':'Entrez votre Prenom'}),
                    
                 
                 }

#---------------------PAGE D'INSCRIPTION-----------------

def inscription(request):
     try:
         if request.method=='POST':
             form=logForm(request.POST)
             if form.is_valid():
                 utilisateur=form.save(commit=False)#si le formulaire est bien soumis
                
                 utilisateur.date_joined=timezone.now()#date a l'instant
                
                 utilisateur.is_superuser=False
                 
                 utilisateur.is_staff=False
               
                 utilisateur.is_active=True
                 
                 utilisateur.last_login=timezone.now()
               
                 mot_de_passe_hascher=make_password(form.cleaned_data['password'])#hashage du mot de passe
                 
                 utilisateur.password=mot_de_passe_hascher #on remplace le mot de passe par le mot de passe hascher
                 
                 utilisateur.save()


                 #Message de confirmation
                 messages.success(request,'Inscription Reussite')
                 #enregistrement dans la base de donnee Client
                 client.objects.create(id_client=utilisateur.id, username=form.cleaned_data['username'],nom=form.cleaned_data['first_name'],prenom=form.cleaned_data['last_name'],email=form.cleaned_data['email'],dateinscription=utilisateur.date_joined,password=mot_de_passe_hascher,contact=100,datenaissance='2025-01-01',lieunaissance='',paysresidence='',villeresidence='',photoidentite='',carteidentite='')
                 return redirect(f'informations/{utilisateur.id}')
             else:
                 messages.error(request,'Formulaire non valide')
                 for fiels,errors in form.errors.items:#recuperations des erreurs
                     for error in errors:
                        messages.error(request,f"{field}:{error}")

         else:
             form=logForm()
     except Exception as e:
         print(f"Erreur lors de l'inscription:{str(e)}")
     return render(request, 'inscription.html', {'form':form})

#PAGE DE CONNEXION

#formulaire de connexion


#-----------------PAGE DE CONNEXION-----------

def connexion(request):
    try:
        if request.method == 'POST':
            form = AuthenticationForm(request,request.POST)
            if form.is_valid():
                nom = form.cleaned_data['username']
                password = form.cleaned_data['password']

                #verification
                utilisateur=authenticate(request,username=nom,password=password)


                if utilisateur is not None:
                    utilisateur.last_login = timezone.now()
                    utilisateur.save()

                    login(request, utilisateur)
                    messages.success(request, 'Connexion réussie')
                    return redirect('Accueil', id_ins=utilisateur.id)
                else:
                    messages.error(request, 'Nom d’utilisateur ou mot de passe incorrect.')
            else:
                for field, errors in form.errors.items():
                    for error in errors:
                        messages.error(request, f"{field} : {error}")
        else:
            form = AuthenticationForm(request)
    except Exception as e:
        print(f"ERREUR LORS DE LA CONNEXION : {str(e)}")
        messages.error(request, "Une erreur s’est produite. Veuillez réessayer.")

    return render(request, 'connexion.html', {'form': form})


#----------ACCUEIL CLIENT-----------
""""
def accueilClient(request,id_ins):
    client_ins=client.objects.get(id_client=id_ins)
    return render(request, '', {'client_ins': client_ins})
"""

#Vue pour le remplissage d'informations sur le clients
class informationForm(forms.ModelForm):
    class Meta:
        model=client
        fields=['datenaissance','lieunaissance','contact','paysresidence','villeresidence','photoidentite','carteidentite']
        labels = {
            #'username':"nom d'utilisateur",
            #'nom': 'Nom de famille',
            #'prenom': 'Prénom',
            'datenaissance': 'Date de naissance',
            'lieunaissance': 'Lieu de naissance',
            'contact': 'Numéro de téléphone',
           # 'email': 'Adresse email',
            'paysresidence': 'Pays de résidence',
            'villeresidence': 'Ville de résidence',
            'photoidentite': 'Photo d’identité',
            'carteidentite': 'Carte d’identité',
        }

        widgets = {
            #'username':forms.TextInput(attrs={'class':'form-control'}),
            #'nom': forms.TextInput(attrs={'class': 'form-control'}),
            #'prenom': forms.TextInput(attrs={'class': 'form-control'}),
            'datenaissance': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'lieunaissance': forms.TextInput(attrs={'class': 'form-control','placeholder': 'Date de naissance'}),
            'contact': forms.TextInput(attrs={'class': 'form-control','placeholder':'Numero de telephone'}),
           # 'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'paysresidence': forms.TextInput(attrs={'class': 'form-control','placeholder':'pays de residence'}),
            'villeresidence': forms.TextInput(attrs={'class': 'form-control','placeholder':'Ville de reisidence'}),
            'photoidentite': forms.FileInput(attrs={'class': 'form-control','placeholder':"Photo didentite"}),
            'carteidentite': forms.FileInput(attrs={'class': 'form-control','placeholder':"Carte d'identite"})
        }
        def __init__(self,*args,**kwargs):
            super(informationForm,self).__init__(*args,**kwargs)
            for field in ['username','nom','prenom',]:
                self.fields[field].disabled=True #Desactivation des champs nom et prenom


#-----------------PAGE D'INFORMATIONS SUR LE CLIENT----------

def informations(request,u_id): #u_id id de l'utilisateur
    utilisateur = client.objects.get(id_client=u_id)
    try:
        if request.method=='POST':
            form=informationForm(request.POST,request.FILES)

            #Validite du formulaire
            if form.is_valid():

                #enregistrement dans le client
                utilisateur.contact=form.cleaned_data['contact']
                utilisateur.lieunaissance=form.cleaned_data['lieunaissance']
                utilisateur.paysresidence=form.cleaned_data['paysresidence']
                utilisateur.villeresidence=form.cleaned_data['villeresidence']
                utilisateur.datenaissance=form.cleaned_data['datenaissance']



                # Uplodaer les fichiers
                for i in ['photoidentite', 'carteidentite']:
                    fichier = request.FILES.get(i)
                    # Verificaation de l'importation
                    if fichier:

                        nom_fichier = fichier.name

                        # creer un nouveau dossier dans /media/utilisateurs
                        dossier=os.path.join(settings.MEDIA_ROOT,'Utilisateurs',f'{utilisateur.username}')
                        os.makedirs(dossier, exist_ok=True)

                        chemin_dossier=os.path.join(dossier,nom_fichier)




                     # Sauvergarde du fichier dans le dossier
                        with open(chemin_dossier, 'wb') as destination:
                            for chunk in fichier.chunks():
                                destination.write(chunk)
                # enregistrement dans la base de donnee Client
                        if i=='carteidentite':
                            utilisateur.carteidentite =chemin_dossier
                        elif i=='photoidentite':
                            utilisateur.photoidentite = chemin_dossier

                utilisateur.save()
                return redirect('Connexion')  # se diriger vers l'accueil

                  #si le formulaire n'est pas valide
            else:
                for field,errors in form.errors.items():
                    for error in errors:
                        messages.error(request, f"{field} : {error}") #Affichage des erreurs

      # form=informationForm(initial={'username':utilisateur.username,'nom':utilisateur.first_name,'prenom':utilisateur.last_name,'email':utilisateur.email})
        else:
            form=informationForm()


    except Exception as e:
        print(f"ERREUR:{str(e)}") #exception

    return render(request,'informations.html',{'form':form})



#---------------PAGE DE D'INSCRIPTION POUR UNE COMPAGNIE--------------
#definition du formulaire d'inscription
class formCompInscription(forms.ModelForm):
    class Meta:
        model = compagnie
        fields = ['nom','directeur_now','adresse','contact','email','compte','annexe','password','createur','nombrepersonnelle','capacite','datecreation']#tous les attributs
        labels={
            'creator_now':'Date de la compte',
            'datecreation':'Date de creation',
            'directeur_now':'directeur(e) actuel(e)',
            'password':'mot de passe',
        }
        widgets={'annexe':forms.CheckboxInput(attrs={'class':'form-checkbox-input'}),
                 'password':forms.PasswordInput(attrs={'type':'password','class':'form-control','placeholder':'ici entrer votre mot de passe'}),
                 'email':forms.EmailInput(attrs={'type':'email','class':'form-control','placeholder':'ex:dg@gmail.com'}),
                 'datecreation':forms.DateInput(attrs={'type':'date','class':'form-control','placeholder':'Date de creation'}),

                 }
#definition de la vue d'inscription

def compInscription(request):
    try:
        if request.method=='POST':
            form=formCompInscription(request.POST)
            if form.is_valid():
                utilisateur=form.save(commit=False)

                #hashons le mot de passe
                utilisateur.password=make_password(form.cleaned_data['password'])
                utilisateur.save()

                form.save()
                messages.success(request,'Inscription reussite')
                return redirect('compConnexion') #retouner vers la page de connexion
            else:
                for field,errors in form.errors.items():
                    for error in errors:
                        messages.error(request, f"{field} : {error}")
        else:
            form=formCompInscription()
    except Exception as e:
       messages.error(request,f"ERREUR:{str(e)}")
    return render(request,'compInscription.html',{'form':form})





#definition du formulaire de connnexion

class formCompConnexion(forms.ModelForm):
    class Meta:
        model=compagnie
        fields=['nom','password']
        labels={
            'password':'mot de passe',
            'nom':"nom d'utilisateur",
        }
        widgets={'password':forms.PasswordInput(attrs={'class':'form-control','placeholder':'mot de passe'}),
                 'nom':forms.TextInput(attrs={'class':'form-control','placeholder':'nom de la compagnie'})}


#definition de la vue de connexion

def compConnexion(request):
    try:
        if request.method=='POST':
             form=formCompConnexion(request.POST)
             if form.is_valid():
                 try:
                     comp=compagnie.objects.get(nom=form.cleaned_data['nom'])
                     
                     

                     if check_password(form.cleaned_data['password'],comp.password):
                         
                         
                         
                         
                         messages.success(request,'Connexion reussite')
                         return redirect('dashbord_compagnie',comp_id=comp.id_comp)
                     else :
                         messages.error(request,"Mot de passe incorrect ou nom d'utilisateur incorrect veuillez ressayer ")

                 except compagnie.DoesNotExist:
                    messages.error(request, "La compagnie n'existe pas")

             else:
                 for field,errors in form.errors.items():
                     for error in errors:
                         print(F'ERREUR {field} : {error}')
                     messages.error('formulaire non valide')
        #si c'est un get
        else:
           form=formCompConnexion()
    except Exception as e:
        print(f"ERREUR:{str(e)}")


    return render(request,'ConnexionCompagnie.html',{'form':form})















