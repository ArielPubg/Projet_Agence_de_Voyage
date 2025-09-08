# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AgenceAdmin(models.Model):
    id_admin = models.BigAutoField(primary_key=True)
    nom = models.CharField(max_length=255, blank=True, null=True)
    prenom = models.CharField(max_length=255, blank=True, null=True)
    email = models.CharField(max_length=255, blank=True, null=True)
    password = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'agence_admin'


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.BooleanField()
    username = models.CharField(unique=True, max_length=150) 
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.BooleanField()
    is_active = models.BooleanField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class BusAgence(models.Model):
    id_bus = models.BigAutoField(primary_key=True)
    numero_bus = models.IntegerField()
    capacite = models.IntegerField()
    id_comp = models.ForeignKey('Compagnie', models.DO_NOTHING, db_column='id_comp', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'agence'

class AgenceClient(models.Model):
    id_client = models.BigAutoField(primary_key=True)
    username=models.CharField(max_length=255,unique=True)
    nom = models.CharField(max_length=255)
    prenom = models.CharField(max_length=255)
    datenaissance = models.DateField(blank=True, null=True)
    lieunaissance = models.CharField(max_length=255)
    contact = models.IntegerField()
    email = models.CharField(max_length=255, blank=True, null=True)
    paysresidence = models.CharField(max_length=255)
    villeresidence = models.CharField(max_length=255)
    photoidentite = models.CharField(max_length=255)
    carteidentite = models.CharField(max_length=255)
    dateinscription = models.DateTimeField(blank=True, null=True)
    password = models.CharField(max_length=255)

    class Meta:
        managed = True
        db_table = 'clients'



class Compagnie(models.Model):
    id_comp = models.BigAutoField(primary_key=True)
    nom = models.CharField(max_length=255)
    directeur_now = models.CharField(max_length=255)
    createur = models.CharField(max_length=255)
    datecreation=models.DateField(blank=True, null=True)
    nombrepersonnelle = models.IntegerField()
    capacite = models.IntegerField()
    adresse = models.CharField(max_length=255)
    annexe = models.BooleanField(blank=True, null=True)
    contact = models.CharField(max_length=255)
    email = models.CharField(unique=True, max_length=255)
    compte = models.CharField(max_length=255)
    password = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'compagnie'


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.SmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class Facture(models.Model):
    id_fact = models.BigAutoField(primary_key=True)
    id_pay = models.ForeignKey('Payement', models.DO_NOTHING, db_column='id_pay')

    class Meta:
        managed = False
        db_table = 'facture'


class Payement(models.Model):
    id_pay = models.BigAutoField(primary_key=True)
    montant = models.IntegerField()
    mode_de_payement = models.CharField(max_length=255)
    id_client = models.ForeignKey(AgenceClient, models.DO_NOTHING, db_column='id_client')
    id_serv = models.ForeignKey('Service', models.DO_NOTHING, db_column='id_serv')
    validation = models.BooleanField(blank=True, null=True)
    dateheure = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'payement'


class Reservation(models.Model):
    id_reserv = models.BigAutoField(primary_key=True)
    id_client = models.ForeignKey(AgenceClient, models.DO_NOTHING, db_column='id_client')
    id_serv = models.ForeignKey('Service', models.DO_NOTHING, db_column='id_serv')
    dateheure = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'reservation'


class Service(models.Model):
    id_serv = models.BigAutoField(primary_key=True)
    nom_serv = models.CharField(max_length=255)
    cout_serv = models.IntegerField()
    id_comp = models.ForeignKey(Compagnie, models.DO_NOTHING, db_column='id_comp')
    id_bus = models.ForeignKey(BusAgence, models.DO_NOTHING, db_column='id_bus')
    date_dep = models.DateField()
    date_arr = models.DateField()
    heure_dep = models.TimeField()
    heure_arr = models.TimeField()
    lieu_dep = models.CharField(max_length=255)
    lieu_arr = models.CharField(max_length=255)
    partie = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'service'
