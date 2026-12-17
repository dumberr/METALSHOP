from django.urls import path, re_path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("info/", views.info, name="info"),
    path("log/", views.log, name="log"),
    
    path("istoric/", views.istoric, name="istoric"),
    path("despre/", views.despre, name="despre"),
    
    # ^ inceputul adresei, ?P<id> valoarea parametrului id, [0-9]+ unul sau mai multe cifre, $ 
    re_path(r"^accesare(?P<id>[0-9]+)/$", views.detalii_accesare, name="detalii_accesare"),
    
    
    #lab4 querysets
    path("produse/", views.produse, name="produse"),
    path("produse/<int:id>/", views.detalii_album, name="detalii_album"),
    path("categorii/<str:nume>/", views.categorie, name="categorie"),

    #curs 8 - permisiuni
    path("permisiuni/", views.verifica_permisiuni, name="permisiuni"),
    path("contact/", views.in_lucru, name="contact"),
    path("cos_virtual/", views.in_lucru, name="cos_virtual"),
    #lab6
    path("inregistrare/", views.register_view, name="inregistrare"),
    path("login/", views.custom_login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("profil/", views.profil_view, name="profil"),
    path("schimba_parola/", views.change_password_view, name="schimba_parola"),
    path("modifica_date/", views.modifica_date_view, name="modifica_date"),
]