from django.db import models

from django.contrib.postgres.fields import ArrayField

#lab4
from django.urls import reverse


#lab 6
from django.conf import settings

from django.contrib.auth.models import AbstractUser

class Trupa(models.Model):
    id_trupa = models.AutoField(primary_key=True)

    nume_trupa = models.CharField(
        max_length=100,
        unique=True,
        error_messages={
            "unique": "Exista deja o trupa cu acest nume.",
            "blank": "Numele trupei este obligatoriu.",
            "max_length": "Numele trupei este prea lung."
        }
    )

    tara = models.CharField(
        max_length=60,
        null=True,
        blank=True
    )

    an_infiintare = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Anul infiintarii trupei, nu anul lansarii primului album."
    )

    activa = models.BooleanField(default=True)

    class Meta:
        ordering = ["nume_trupa"]
        verbose_name_plural = "Trupe"

        indexes = [
            models.Index(fields=["an_infiintare"], name="trupa_an_idx")
        ]

        constraints = [
            models.CheckConstraint(
                condition=models.Q(an_infiintare__gte=1900) |models.Q(an_infiintare__isnull=True),
                name="trupa_an_min_1900",
                violation_error_message="Anul infiintarii trebuie sa fie cel putin 1900."
            )
        ]

    def __str__(self):
        return self.nume_trupa



class CasaDiscuri(models.Model):
    id_casa = models.AutoField(primary_key=True)

    nume_label = models.CharField(
        max_length=100,
        unique=True,
        error_messages={
            "unique": "Exista deja o casa de discuri cu acest nume.",
            "blank": "Numele casei de discuri este obligatoriu.",
            "max_length": "Numele este prea lung."
        }
    )

    tara_sediu = models.CharField(
        max_length=60,
        null=True,
        blank=True,
        help_text="Tara in care se afla sediul principal."
    )

    website = models.URLField(
        null=True,
        blank=True,
        help_text="Adresa completa a site-ului, de exemplu https://example.com.",
        error_messages={
            "invalid": "Introduceti o adresa URL valida."
        }
    )

    class Meta:
        ordering = ["nume_label"]
        verbose_name_plural = "Case de discuri"

        indexes = [
            models.Index(fields=["tara_sediu"], name="casa_tara_idx")
        ]

    def __str__(self):
        return self.nume_label
    
    
    

class GenMuzical(models.Model):
    id_gen = models.AutoField(primary_key=True)

    nume_gen = models.CharField(
        max_length=80,
        unique=True,
        error_messages={
            "unique": "Exista deja un gen muzical cu acest nume.",
            "blank": "Numele genului muzical este obligatoriu.",
            "max_length": "Numele genului muzical este prea lung."
        }
    )

    descriere = models.TextField(
        null=True,
        blank=True,
        help_text="O scurta descriere a caracteristicilor genului muzical."
    )

    class Meta:
        verbose_name_plural = "Genuri muzicale"

    def __str__(self):
        return self.nume_gen
    

#albume


class Album(models.Model):
    id_album = models.AutoField(primary_key=True)

    nume_album = models.CharField(
        max_length=150,
        db_index=True,
        error_messages={
            "blank": "Numele albumului este obligatoriu.",
            "max_length": "Numele albumului este prea lung."
        }
    )

    an_lansare = models.PositiveIntegerField(
        help_text="Anul in care a fost lansat albumul."
    )

    pret = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        error_messages={
            "invalid": "Introduceti un pret valid.",
            "max_digits": "Pretul are prea multe cifre."
        }
    )

    stoc = models.PositiveIntegerField(default=0)

    data_adaug = models.DateTimeField(auto_now_add=True)

    taguri = ArrayField(
        models.CharField(max_length=50),
        default=list,
        blank=True
    )
    
    #queryset
    imagine = models.ImageField(
        upload_to="albume/",
        null=True,
        blank=True
    )

    trupa = models.ForeignKey(
        Trupa,
        on_delete=models.PROTECT,
        related_name="albume"
    )

    casa_discuri = models.ForeignKey(
        CasaDiscuri,
        on_delete=models.PROTECT,
        related_name="albume"
    )

    genuri = models.ManyToManyField(
        GenMuzical,
        related_name="albume"
    )

    class Meta:
        ordering = ["nume_album"]
        verbose_name_plural = "Albume"
        
        #permisiuni personalizate (curs 8)
        permissions = [
            ("ascunde_album", "Poate ascunde un album din lista vizibila pentru clienti"),
            ("modifica_pret_album", "Poate modifica pretul unui album"),
        ]

        indexes = [
            models.Index(fields=["pret"], name="album_pret_idx"),
            models.Index(fields=["an_lansare"], name="album_an_idx")
        ]

        constraints = [
            models.CheckConstraint(
                condition=models.Q(pret__gt=0),
                name="album_pret_pozitiv"
            ),
            models.CheckConstraint(
                condition=models.Q(an_lansare__gte=1900),
                name="album_an_min_1900"
            )
        ]

    def __str__(self):
        return self.nume_album
    
    #queryset
    def get_absolute_url(self):
        return reverse("detalii_album", args=[self.id_album])
    

class Colectie(models.Model):
    class Sezon(models.TextChoices):
        PERMANENT = "permanent", "Permanent"
        PRIMAVARA = "primavara", "Primavara"
        VARA = "vara", "Vara"
        TOAMNA = "toamna", "Toamna"
        IARNA = "iarna", "Iarna"

    id_colectie = models.AutoField(primary_key=True)

    nume = models.CharField(
        max_length=100,
        unique=True,
        error_messages={
            "unique": "Exista deja o colectie cu acest nume.",
            "blank": "Numele colectiei este obligatoriu."
        }
    )

    descriere = models.TextField(null=True, blank=True)

    tematica = models.CharField(
        max_length=100,
        help_text="Tematica muzicala a colectiei, de exemplu albume clasice."
    )

    sezon = models.CharField(
        max_length=20,
        choices=Sezon.choices,
        default=Sezon.PERMANENT
    )

    procent_reducere = models.PositiveIntegerField(
        default=0,
        blank=True,
        help_text="Reducerea aplicata colectiei, intre 0 si 100."
    )

    culoare = models.CharField(
        max_length=7,
        default="#8B1E2D",
        help_text="Culoarea reprezentativa in format hexazecimal."
    )

    sigla = models.ImageField(
        upload_to="colectii/",
        null=True,
        blank=True
    )

    albume = models.ManyToManyField(
        Album,
        related_name="colectii",
        #queryset
        blank=True
    )

    class Meta:
        ordering = ["nume"]
        verbose_name_plural = "Colectii"

        constraints = [
            models.CheckConstraint(
                condition=models.Q(procent_reducere__gte=0) & models.Q(procent_reducere__lte=100),
                name="colectie_reducere_valida"
            )
        ]

    def __str__(self):
        return self.nume
    

class PiesaAlbum(models.Model):
    id_piesa = models.AutoField(primary_key=True)

    album = models.ForeignKey(
        Album,
        on_delete=models.CASCADE,
        related_name="piese"
    )

    nr_piesa = models.PositiveIntegerField(
        help_text="Pozitia piesei in album, incepand de la 1."
    )

    titlu_piesa = models.CharField(
        max_length=150,
        error_messages={
            "blank": "Titlul piesei este obligatoriu.",
            "max_length": "Titlul piesei este prea lung."
        }
    )

    durata_secunde = models.PositiveIntegerField(
        help_text="Durata piesei exprimata in secunde."
    )

    este_bonus = models.BooleanField(default=False)

    class Meta:
        ordering = ["album_id", "nr_piesa"]
        verbose_name_plural = "Piese album"

        constraints = [
            models.UniqueConstraint(
                fields=["album", "nr_piesa"],
                name="piesa_album_numar_unic"
            ),
            models.CheckConstraint(
                condition=models.Q(nr_piesa__gte=1),
                name="piesa_numar_pozitiv"
            ),
            models.CheckConstraint(
                condition=models.Q(durata_secunde__gt=0),
                name="piesa_durata_pozitiva"
            )
        ]

    def __str__(self):
        return f"{self.album} - {self.nr_piesa}. {self.titlu_piesa}"
    
    
    
    #lab6
    
    
class CustomUser(AbstractUser):
    # username, first_name, last_name, email si password vin din AbstractUser
    telefon = models.CharField(
        max_length=15,
        help_text="Numarul de telefon, de exemplu 0722123456"
    )

    data_nasterii = models.DateField(
        help_text="Data nasterii, in formatul AAAA-LL-ZZ"
    )

    tara = models.CharField(
        max_length=50,
        default="Romania"
    )

    # campuri cerute si la createsuperuser
    REQUIRED_FIELDS = ["email", "telefon", "data_nasterii"]

    class Meta:
        verbose_name = "Utilizator"
        verbose_name_plural = "Utilizatori"

    def __str__(self):
        return self.username


class Profil(models.Model):
    utilizator = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profil"
    )

    oras = models.CharField(max_length=50, blank=True)
    adresa = models.CharField(max_length=200, blank=True)
    cod_postal = models.CharField(max_length=6, blank=True)

    class Meta:
        verbose_name_plural = "Profiluri"

    def __str__(self):
        return f"Profil {self.utilizator}"


class Comanda(models.Model):
    class Status(models.TextChoices):
        PLASATA = "plasata", "Plasata"
        IN_LIVRARE = "in_livrare", "In livrare"
        LIVRATA = "livrata", "Livrata"
        ANULATA = "anulata", "Anulata"

    class MetodaPlata(models.TextChoices):
        CARD = "card", "Card"
        RAMBURS = "ramburs", "Ramburs"

    id_comanda = models.AutoField(primary_key=True)

    utilizator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="comenzi"
    )

    data_comanda = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PLASATA
    )

    metoda_plata = models.CharField(
        max_length=20,
        choices=MetodaPlata.choices,
        default=MetodaPlata.CARD
    )

    livrare_curier = models.BooleanField(default=True)

    # many-to-many cu Album, prin tabelul intermediar care retine cantitatea
    albume = models.ManyToManyField(
        Album,
        through="ComandaAlbum",
        related_name="comenzi"
    )

    class Meta:
        ordering = ["-data_comanda"]
        verbose_name_plural = "Comenzi"

    def __str__(self):
        return f"Comanda {self.id_comanda} - {self.utilizator}"


class ComandaAlbum(models.Model):
    comanda = models.ForeignKey(Comanda, on_delete=models.CASCADE)
    album = models.ForeignKey(Album, on_delete=models.PROTECT)

    cantitate = models.PositiveIntegerField(default=1)

    pret_unitar = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        help_text="Pretul albumului la momentul comenzii"
    )

    class Meta:
        verbose_name_plural = "Albume din comenzi"

        constraints = [
            models.UniqueConstraint(
                fields=["comanda", "album"],
                name="comanda_album_unic"
            ),
            models.CheckConstraint(
                condition=models.Q(cantitate__gte=1),
                name="comanda_album_cantitate_min_1"
            )
        ]

    def __str__(self):
        return f"{self.cantitate} x {self.album} (comanda {self.comanda_id})"


class Departament(models.Model):
    id_departament = models.AutoField(primary_key=True)

    nume = models.CharField(max_length=50, unique=True)
    descriere = models.TextField(blank=True)

    # Angajat e definit mai jos, de aceea il dam ca string
    sef = models.ForeignKey(
        "Angajat",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="departamente_conduse"
    )

    class Meta:
        ordering = ["nume"]
        verbose_name_plural = "Departamente"

    def __str__(self):
        return self.nume


class TipMesaj(models.Model):
    id_tip = models.AutoField(primary_key=True)

    nume = models.CharField(max_length=30, unique=True)

    zile_minime_asteptare = models.PositiveIntegerField(
        default=2,
        help_text="Numarul minim de zile de asteptare pentru acest tip de mesaj"
    )

    # ce departamente pot primi acest tip de mesaj
    departamente = models.ManyToManyField(
        Departament,
        related_name="tipuri_mesaje"
    )

    class Meta:
        verbose_name = "Tip mesaj"
        verbose_name_plural = "Tipuri mesaje"

    def __str__(self):
        return self.nume


class Angajat(models.Model):
    id_angajat = models.AutoField(primary_key=True)

    utilizator = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="angajat"
    )

    departament = models.ForeignKey(
        Departament,
        on_delete=models.PROTECT,
        related_name="angajati"
    )

    post = models.CharField(max_length=50)

    salariu = models.DecimalField(max_digits=8, decimal_places=2)

    data_angajarii = models.DateField()

    class Meta:
        verbose_name_plural = "Angajati"

    def __str__(self):
        return f"{self.utilizator} ({self.post})"


class Review(models.Model):
    id_review = models.AutoField(primary_key=True)

    utilizator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reviewuri"
    )

    album = models.ForeignKey(
        Album,
        on_delete=models.CASCADE,
        related_name="reviewuri"
    )

    nota = models.PositiveSmallIntegerField(help_text="Nota de la 1 la 5")
    text = models.TextField(blank=True)
    data_review = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-data_review"]
        verbose_name_plural = "Review-uri"

        constraints = [
            models.CheckConstraint(
                condition=models.Q(nota__gte=1) & models.Q(nota__lte=5),
                name="review_nota_1_5",
                violation_error_message="Nota trebuie sa fie intre 1 si 5."
            ),
            models.UniqueConstraint(
                fields=["utilizator", "album"],
                name="review_unic_per_album"
            )
        ]

    def __str__(self):
        return f"{self.utilizator} - {self.album}: {self.nota}"


class Voucher(models.Model):
    id_voucher = models.AutoField(primary_key=True)

    utilizator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="vouchere"
    )

    cod = models.CharField(max_length=20, unique=True)
    procent_reducere = models.PositiveIntegerField()
    data_expirare = models.DateField()
    folosit = models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = "Vouchere"

        constraints = [
            models.CheckConstraint(
                condition=models.Q(procent_reducere__gte=1) & models.Q(procent_reducere__lte=100),
                name="voucher_procent_1_100",
                violation_error_message="Procentul trebuie sa fie intre 1 si 100."
            )
        ]

    def __str__(self):
        return self.cod


class ListaFavorite(models.Model):
    id_lista = models.AutoField(primary_key=True)

    utilizator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="liste_favorite"
    )

    nume = models.CharField(max_length=50, default="Favorite")
    data_creare = models.DateTimeField(auto_now_add=True)

    albume = models.ManyToManyField(
        Album,
        blank=True,
        related_name="liste_favorite"
    )

    class Meta:
        verbose_name = "Lista favorite"
        verbose_name_plural = "Liste favorite"

    def __str__(self):
        return f"{self.nume} ({self.utilizator})"





