
// Declaration des variables

const id_serv = document.querySelectorAll('.id_serv');
const dialogue_reserv = document.getElementById('dialogue-reserv');
const dialog_text = document.getElementById('dialogue-text');
const info_text = document.querySelectorAll('.dialogue-reservation-info');
const echec_reservation = document.querySelector('.echec-reservation');
const btn_reserv_annuler = document.getElementById('btn-annuler-echec');
let id_serv_id = "service-"; //Numero du service qui va etre envoye a la vue django
const id_client = document.getElementById('id-client');
const btn_confirmer = document.getElementById('btn-confirmer');


// Bouton de reservation et identification des services

const btn_reserver_balise = [];
/*
const nom_comp = [];
const l_dep = [];
const l_arr = [];
const d_dep = [];
const h_dep = [];
const d_arr = [];
const h_arr = [];
const cout = [];
*/
for(let i=0; i < id_serv.length;i++){
    btn_reserver_balise.push(id_serv[i]);
/*    nom_comp.push(document.getElementById('nom_comp-' + id_serv[i].innerHTML.trim()));
    l_dep.push(document.getElementById('l_dep-' + id_serv[i].innerHTML.trim()));
    l_arr.push(document.getElementById('l_arr-' + id_serv[i].innerHTML.trim()));
    d_dep.push(document.getElementById('d_dep-' + id_serv[i].innerHTML.trim()));
    h_dep.push(document.getElementById('h_dep-' + id_serv[i].innerHTML.trim()));
    d_arr.push(document.getElementById('d_arr-' + id_serv[i].innerHTML.trim()));
    h_arr.push(document.getElementById('h_arr-' + id_serv[i].innerHTML.trim()));
    cout.push(document.getElementById('cout-' + id_serv[i].innerHTML.trim()));*/

} ;
    
 // Fonction pour extraire les chiffres dans une chaine de caractere
 function getNumber(str){
    return str.match(/\d/g || []).join('');
 };

// Association des services aux boutons
btn_reserver = btn_reserver_balise.map(btn =>
 {  return 'btn-reserver-' + btn.innerHTML;}
 
);

// Recuperation des services

/* The line `let id_serv = 'service-';` is declaring a variable `id_serv` and initializing it with the
string value `'service-'`. This variable is later used to store the identifier of a specific service
that will be sent to the Django view. */


// Ajout d'un evenement a chaque click du bouton reserver

for(let i = 0;i < btn_reserver.length;i++){
      document.getElementById(btn_reserver[i]).addEventListener('click', function(){
    
    if (info_text[i].id == getNumber(btn_reserver[i])){

        id_serv_id = "service-" + getNumber(btn_reserver[i]);
        dialog_text.innerHTML = info_text[i].innerHTML;
         dialogue_reserv.showModal();
        

    }
});
}

// Lors d'Annulation

document.getElementById('btn-annuler').addEventListener('click', function(){

    dialogue_reserv.close();
    echec_reservation.showModal();

});

// click du bouton 'non'

btn_reserv_annuler.addEventListener('click', function(){
    echec_reservation.close();
    for(let i = 0;i < btn_reserver.length;i++){

        dialog_text.innerHTML = info_text[i].innerHTML;
        
    }
     dialogue_reserv.showModal();

});

// l'utilisateur confirme la reservation 

btn_confirmer.addEventListener('click', function(){

    // Envoie des informations a la vue django
   
});

 


