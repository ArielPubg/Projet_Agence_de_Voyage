from django.urls import path,include
from gestion_compagnie.views import dashbord_compagnie 

urlpatterns = [
    path('',dashbord_compagnie,name='dashbord_compagnie'),
]