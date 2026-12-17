from django.http import HttpResponse, request

from datetime import datetime

from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger


from django.shortcuts import render, redirect

from django.contrib import messages

from django.core.mail import send_mail

#lab4 querysets
from urllib.parse import urlencode

from django.conf import settings

from .models import Album, Colectie


# 4
class Accesare:
    id_urmator = 1

    def __init__(self, ip_client, url, parametri=None):
        self.id = Accesare.id_urmator
        Accesare.id_urmator += 1

        self.ip_client = ip_client
        self.url = url
        self.parametri = parametri if parametri is not None else {}
        self.data = datetime.now()
        
    def lista_parametri(self):
        lista = []

        for nume in self.parametri:
            
            valori = self.parametri.getlist(nume)
            
            for valoare in valori:
                
                if valoare == "":
                    valoare = None
                    
                    
                lista.append((nume, valoare))

        return lista
    
    #6
    def string_url(self):
        return self.url
        
    def pagina(self):
        return "/" + self.url.split("/", 3)[3].split("?")[0]
    

    #7
    def calculeaza_data(self, format="{zi_saptamana}, {zi} {luna} {an}", mod=""):
        zile = ["Luni", "Marți", "Miercuri", "Joi", "Vineri", "Sâmbătă", "Duminică"]

        luni = ["Ianuarie", "Februarie", "Martie", "Aprilie", "Mai", "Iunie",
                "Iulie", "August", "Septembrie", "Octombrie", "Noiembrie", "Decembrie"]

        #10
        data_format = format.format(
            zi_saptamana=zile[self.data.weekday()],
            zi=self.data.day,
            luna=luni[self.data.month - 1],
            an=self.data.year
        )
        
        just_data = f"{self.data.day} {luni[self.data.month - 1]} {self.data.year}"
        ora = f"{self.data.hour:02d}:{self.data.minute:02d}:{self.data.second:02d}"
        
        if mod == "zi":
            out = just_data
        elif mod == "timp":
            out = ora
        else:
            out = f"{data_format}, {ora}"
            
        # html in template
        return out
    #9
    
    def __str__(self):
        return (
            f"id: {self.id}\n"
            f"ip_client: {self.ip_client}\n"
            f"string_url: {self.string_url()}\n"
            f"pagina: {self.pagina()}\n"
            f"calculeaza_data: {self.calculeaza_data(mod='text')}\n"
            f"lista_parametri: {self.lista_parametri()}"
        )
    

lista_accesari = []

def index(request):
    trimite_email() 
    accesare = Accesare(
        #request.META.get("REMOTE_ADDR"),
        #8
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )
    
    lista_accesari.append(accesare)
    
    print(accesare)
    
    

    

    #return HttpResponse("Metalshop este un magazin online specializat in comercializarea albumelor muzicale din genul metal si subgenurile acestuia.")

    # render template index.html care extinde baza.html 
    return render(request, "albume/index.html")

def info(request):
    
    accesare = Accesare(
        #request.META.get("REMOTE_ADDR"),
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )
    
    lista_accesari.append(accesare)
    
    print(accesare)
    
    mod = request.GET.get("data", "")
    
    print(mod)
    
    out = accesare.calculeaza_data(mod=mod)
    

    
    #print(accesare.data.strftime("%A, %d %B %Y"))
    
    
    #now = datetime.now()
    
    #zile = ["Luni", "Marți", "Miercuri", "Joi", "Vineri", "Sâmbătă", "Duminică"]

    #luni = ["Ianuarie", "Februarie", "Martie", "Aprilie", "Mai", "Iunie",   
    #    "Iulie", "August", "Septembrie", "Octombrie", "Noiembrie", "Decembrie"]
    
    #data_fix = f"{zile[now.weekday()]}, {now.day} {luni[now.month - 1]} {now.year}"

    #ora_fix = f"{now.hour:02d}:{now.minute:02d}:{now.second:02d}"
    
    
    
    
    #data_fix = accesare.calculeaza_data()

    #ora_fix = f"{accesare.data.hour:02d}:{accesare.data.minute:02d}:{accesare.data.second:02d}"
    
    # Trimitem rezultatul către template.
    return render(request, "albume/info.html", {
        "out": out
    })

#lab2

def log(request):
    
    accesare = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )

    lista_accesari.append(accesare)
    print(accesare)
    
    ultimele = request.GET.get("ultimele")

    accesari = lista_accesari
    eroare = ""

    if ultimele is not None:
        if not ultimele.isdigit():
            eroare = "Eroare: parametrul ultimele trebuie sa fie un numar intreg."
            accesari = []
        else:
            n = int(ultimele)

            if n == 0:
                accesari = []
            elif n > len(lista_accesari):
                
                eroare = f"Exista doar {len(lista_accesari)} accesari fata de {n} accesari cerute"
            else:
                accesari = lista_accesari[-n:]      
    
        #1.2
    afis_nr = request.GET.get("accesari") == "nr"
    
    nr_accesari = len(lista_accesari)
    
    iduri = request.GET.getlist("iduri")

    dubluri = request.GET.get("dubluri", "false") == "true"


    if iduri:
        accesari_selectate = []
        iduri_vazute = []


        for grup in iduri:
            for id_text in grup.split(","):

                if id_text.isdigit():
                    id_cautat = int(id_text)

                
                    if not dubluri and id_cautat in iduri_vazute:
                        continue

                
                    for a in accesari:
                        if a.id == id_cautat:
                            accesari_selectate.append(a)
                            iduri_vazute.append(id_cautat)
                            break

        accesari = accesari_selectate    
        
        #1.3
    afis_detalii = request.GET.get("accesari") == "detalii"

    nume_parametri = []

    for nume in request.GET:
        for valoare in request.GET.getlist(nume):
            nume_parametri.append(nume)

    nr_parametri = len(nume_parametri)
    
    
    #1.4
    tabel = request.GET.get("tabel")

    proprietati = ["id", "ip_client", "url", "parametri", "data"]

    coloane = []
    randuri = []
    afis_tabel = False

    if tabel is not None:
        if tabel == "tot":
            
            coloane = proprietati
        else:
            
            coloane = tabel.split(",")

        
        if all(col in proprietati for col in coloane):
            afis_tabel = True

            for accesare in accesari:
                
                date_accesare = {
                    "id": accesare.id,
                    "ip_client": accesare.ip_client,
                    "url": accesare.url,
                    "parametri": accesare.parametri,
                    "data": accesare.data
                }

                rand = []

                
                for col in coloane:
                    rand.append(date_accesare[col])

                randuri.append(rand)
        else:
            eroare = "Eroare: tabelul contine proprietati inexistente."                                           

    #nr de accesari
    numarari_pagini = {}

    for a in lista_accesari:
        pagina = a.pagina()

        if pagina in numarari_pagini:
            numarari_pagini[pagina] += 1
        else:
            numarari_pagini[pagina] = 1

    #listele min si max
    pagina_max = ""
    pagina_min = ""
    max_accesari = 0
    min_accesari = len(lista_accesari) + 1

    for pagina, nr in numarari_pagini.items():
        if nr > max_accesari:
            max_accesari = nr
            pagina_max = pagina

        if nr < min_accesari:
            min_accesari = nr
            pagina_min = pagina

    
    return render(request, "albume/log.html", 
{
    "accesari": accesari,
    "eroare": eroare,
    "afis_nr": afis_nr,
    "nr_accesari": nr_accesari,

    #3
    "afis_detalii": afis_detalii,
    "nume_parametri": nume_parametri,
    "nr_parametri": nr_parametri,
    
    #4
    "afis_tabel": afis_tabel,
    "coloane": coloane,
    "randuri": randuri,
    
    #5
    "pagina_max": pagina_max,
    "max_accesari": max_accesari,
    "pagina_min": pagina_min,
    "min_accesari": min_accesari
    })
    
def istoric(request):
    accesare = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )


    lista_accesari.append(accesare)
    print(accesare)

    return render(request, "albume/istoric.html")


def despre(request):
    accesare = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )

    lista_accesari.append(accesare)
    print(accesare)

    return render(request, "albume/despre.html")
    
def detalii_accesare(request, id):
    # Memorăm și vizita paginii de detalii.
    accesare_noua = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )

    lista_accesari.append(accesare_noua)
    print(accesare_noua)

    # caut accesarea
    accesare_cautata = None

    for a in lista_accesari:
        if a.id == int(id):
            accesare_cautata = a
            break

    # send to template
    return render(request, "albume/accesare.html", {
        "accesare": accesare_cautata,
        "id": id
    })
    
def in_lucru(request):
    accesare = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )

    lista_accesari.append(accesare)
    
    messages.error(request, "error.")

    return render(request, "albume/in_lucru.html")


def trimite_email():
    send_mail(
        subject='Salutare!',
        message='Salut. Ce mai faci?',
        html_message='<h1>Salut</h1><p>Ce mai faci?</p>',
        from_email='djangorares@gmail.com',
        recipient_list=['djangorares@gmail.com'],
        fail_silently=False,
    )
    

#lab4

COLOANE_SORTARE = {
    "nume_album": "Nume",
    "pret": "Preț",
    "an_lansare": "An lansare",
    "stoc": "Stoc"
}

def construieste_parametri(sort, coloana, taguri):  
    perechi = []

    if sort:
        perechi.append(("sort", sort))
        perechi.append(("coloana", coloana))

    for tag in taguri:
        perechi.append(("tag", tag))

    sir = urlencode(perechi)

    if sir:
        sir += "&"

    return sir




# functie comuna pentru pagina
def afiseaza_albume(request, albume, categorie=None):
    eroare = ""

    albume = albume.select_related("trupa").prefetch_related("colectii")

    #3
    sort = request.GET.get("sort")
    coloana = request.GET.get("coloana", "nume_album")

    if sort is not None:
        if sort in ["a", "d"] and coloana in COLOANE_SORTARE:
            if sort == "a":
                albume = albume.order_by(coloana, "id_album")
            else:
                albume = albume.order_by("-" + coloana, "id_album")
        else:
            eroare = "Eroare: parametrii de sortare nu sunt valizi."
            sort = None

    #4
    taguri_active = []

    for tag in request.GET.getlist("tag"):
        if tag not in taguri_active:
            taguri_active.append(tag)

    for tag in taguri_active:
        albume = albume.filter(taguri__contains=[tag])

    #5
    butoane_taguri = []

    for tag in taguri_active:
        taguri_ramase = []

        for t in taguri_active:
            if t != tag:
                taguri_ramase.append(t)

        butoane_taguri.append({
            "nume": tag,
            "link_eliminare": "?" + construieste_parametri(sort, coloana, taguri_ramase).rstrip("&")
        })

    #6 paginare (pe albumele deja sortate si filtrate)
    paginator = Paginator(albume, settings.PROD_PER_PAG)
    nr_pagina = request.GET.get("pagina", 1)

    try:
        pagina = paginator.page(nr_pagina)
    except PageNotAnInteger:
        eroare = "Eroare: parametrul pagina trebuie sa fie un numar intreg."
        pagina = paginator.page(1)
    except EmptyPage:
        eroare = "Pagina ceruta nu exista. Se afiseaza ultima pagina."
        pagina = paginator.page(paginator.num_pages)

    return render(request, "albume/produse.html", {
        "pagina": pagina,
        "categorie": categorie,
        "eroare": eroare,

        #3
        "sort": sort,
        "coloana": coloana,
        "coloane_sortare": COLOANE_SORTARE,

        #4, 5
        "taguri_active": taguri_active,
        "butoane_taguri": butoane_taguri,

        #6 parametrii care trebuie pastrati in linkuri
        "param_toti": construieste_parametri(sort, coloana, taguri_active),
        "param_taguri": construieste_parametri(None, None, taguri_active),

        "stoc_min": settings.STOC_MIN
    })


#1
def produse(request):
    accesare = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )

    lista_accesari.append(accesare)
    print(accesare)

    return afiseaza_albume(request, Album.objects.all())


#7
def categorie(request, nume):
    accesare = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )

    lista_accesari.append(accesare)
    print(accesare)

    try:
        colectie = Colectie.objects.get(nume=nume)
    except Colectie.DoesNotExist:
        return render(request, "albume/eroare.html", {
            "mesaj": f"Categoria {nume} nu exista."
        }, status=404)

    return afiseaza_albume(request, colectie.albume.all(), colectie)


#2
def detalii_album(request, id):
    accesare = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )

    lista_accesari.append(accesare)
    print(accesare)

    try:
        album = Album.objects.get(id_album=id)
    except Album.DoesNotExist:
        return render(request, "albume/eroare.html", {
            "mesaj": f"Albumul cu id-ul {id} nu exista."
        }, status=404)

    # k albume alese aleator din aceleasi categorii
    iduri = Album.objects.filter(colectii__in=album.colectii.all()).values_list("id_album", flat=True)

    din_categorie = Album.objects.filter(id_album__in=iduri).exclude(id_album=album.id_album)
    din_categorie = din_categorie.order_by("?")[:settings.NR_PRODUSE_CATEGORIE]

    return render(request, "albume/album.html", {
        "album": album,
        "din_categorie": din_categorie,
        "stoc_min": settings.STOC_MIN
    })
    

    

#permisiuni si grupuri (Curs 8)
PERMISIUNI_VERIFICATE = [
    ("albume.modifica_pret_album", "modifica_pret_album", "modificarea pretului unui album"),
    ("albume.ascunde_album", "ascunde_album", "ascunderea unui album"),
]


def verifica_permisiuni(request):
    accesare = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )

    lista_accesari.append(accesare)
    print(accesare)

    utiliz = request.user
    if utiliz.is_authenticated:
        for permisiune, cod, descriere in PERMISIUNI_VERIFICATE:
            
            if utiliz.has_perm(permisiune):

                proprie = utiliz.user_permissions.filter(codename=cod).exists()
                grupuri = utiliz.groups.filter(permissions__codename=cod)

                if utiliz.is_superuser:
                    sursa = "este superuser, deci are toate permisiunile"
                elif proprie and grupuri.exists():
                    sursa = "permisiune proprie si din grupul " + ", ".join(g.name for g in grupuri)
                elif proprie:
                    sursa = "permisiune proprie"
                else:
                    sursa = "din grupul " + ", ".join(g.name for g in grupuri)

                messages.success(request, f"Utilizatorul {utiliz.username} are permisiunea de {descriere} ({sursa}).")
            else:
                messages.error(request, f"Utilizatorul {utiliz.username} NU are permisiunea de {descriere}.")

    else:
        messages.warning(request, "Nu sunteti autentificat. Logati-va pentru a verifica permisiunile.")

    return render(request, "albume/permisiuni.html", {
        "utiliz": utiliz
    })
    
    
    
    
#lab6 - inregistrare

from .forms import CustomUserCreationForm, CustomAuthenticationForm, ModificareDateForm

from .models import Profil

from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash

from django.contrib.auth import login, logout


def register_view(request):
    accesare = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )

    lista_accesari.append(accesare)
    print(accesare)

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'albume/inregistrare.html', {'form': form})


#lab6 - login 
def custom_login_view(request):
    accesare = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )

    lista_accesari.append(accesare)
    print(accesare)

    if request.method == 'POST':
        form = CustomAuthenticationForm(data=request.POST, request=request)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if not form.cleaned_data.get('ramane_logat'):
                request.session.set_expiry(0)
            else:
                request.session.set_expiry(24*60*60)  # o zi 
            salveaza_date_sesiune(request, user)
            return redirect('profil')
    else:
        form = CustomAuthenticationForm()
    return render(request, 'albume/login.html', {'form': form})


#lab6 - logout 
def logout_view(request):
    logout(request)
    return redirect('index')

#lab6 - datele utilizatorului memorate in sesiune (Curs 6, slide 42)
def salveaza_date_sesiune(request, user):
    request.session['date_utilizator'] = {
        'username': user.username,
        'prenume': user.first_name,
        'nume': user.last_name,
        'email': user.email,
        'telefon': user.telefon,
        'data_nasterii': str(user.data_nasterii),
        'tara': user.tara,
    }

    # datele din Profil, doar daca exista inregistrarea
    try:
        profil = user.profil
        request.session['date_profil'] = {
            'oras': profil.oras,
            'adresa': profil.adresa,
            'cod_postal': profil.cod_postal,
        }
    except Profil.DoesNotExist:
        request.session['date_profil'] = None


#lab6 - pagina de profil, cu datele luate din sesiune (Curs 6, slide 42)
def profil_view(request):
    accesare = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )

    lista_accesari.append(accesare)
    print(accesare)

    if not request.user.is_authenticated:
        return redirect('login')

    return render(request, 'albume/profil.html', {
        'date_utilizator': request.session.get('date_utilizator'),
        'date_profil': request.session.get('date_profil'),
    })


#lab6 - schimbarea parolei (Curs 6, slide 29)
def change_password_view(request):
    accesare = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )

    lista_accesari.append(accesare)
    print(accesare)

    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, request.user)
            messages.success(request, 'Parola a fost actualizata')
            return redirect('profil')
        else:
            messages.error(request, 'Exista erori.')
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request, 'albume/schimba_parola.html', {'form': form})


#lab6 - modificarea datelor, inclusiv cele din profil
def modifica_date_view(request):
    accesare = Accesare(
        request.ip_client,
        request.build_absolute_uri(),
        request.GET
    )

    lista_accesari.append(accesare)
    print(accesare)

    if not request.user.is_authenticated:
        return redirect('login')

    user = request.user

    try:
        profil = user.profil
    except Profil.DoesNotExist:
        profil = None

    if request.method == 'POST':
        form = ModificareDateForm(request.POST, instance=user)
        if form.is_valid():
            form.save()

            oras = form.cleaned_data.get('oras')
            adresa = form.cleaned_data.get('adresa')
            cod_postal = form.cleaned_data.get('cod_postal')

            if profil is not None:
                # exista deja intrarea in Profil: doar o actualizam
                profil.oras = oras
                profil.adresa = adresa
                profil.cod_postal = cod_postal
                profil.save()
            elif oras or adresa or cod_postal:
                # nu exista: o cream acum, doar daca a completat ceva
                Profil.objects.create(
                    utilizator=user,
                    oras=oras,
                    adresa=adresa,
                    cod_postal=cod_postal
                )

            # datele afisate pe profil vin din sesiune, deci le actualizam si acolo
            user.refresh_from_db()
            salveaza_date_sesiune(request, user)

            messages.success(request, 'Datele au fost actualizate')
            return redirect('profil')
    else:
        initial = {}
        if profil is not None:
            initial = {
                'oras': profil.oras,
                'adresa': profil.adresa,
                'cod_postal': profil.cod_postal,
            }
        form = ModificareDateForm(instance=user, initial=initial)
    return render(request, 'albume/modifica_date.html', {'form': form})





#curs10 - generarea unui pdf pe baza unui template
import os
from weasyprint import HTML

from django.template.loader import render_to_string

import logging
logger = logging.getLogger('django')


def fisier_pdf(vect_ids):
    try:
        cod_html=render_to_string("albume/template.html",
            {
                "date":Album.objects.all()
            })
        html = HTML(string=cod_html)
        print(cod_html)
        html.write_pdf("temp.pdf")
    except Exception as e:
        print(f"Eroare: {e}")
        logger.error("Eroare")