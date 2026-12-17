import re

from datetime import date

from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import CustomUser, Profil

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


#lab6 - formularul de inregistrare
class CustomUserCreationForm(UserCreationForm):
    # campurile din Profil nu sunt in CustomUser
    oras = forms.CharField(max_length=50, required=False, label="Oras")
    adresa = forms.CharField(max_length=200, required=False, label="Adresa")
    cod_postal = forms.CharField(max_length=6, required=False, label="Cod postal")

    class Meta:
        model = CustomUser
        fields = ("username", "first_name", "last_name", "email", "telefon", "data_nasterii", "tara", "password1", "password2")
        labels = {
            "first_name": "Prenume",
            "last_name": "Nume",
            "data_nasterii": "Data nasterii",
            "tara": "Tara"
        }
        widgets = {
            "data_nasterii": forms.DateInput(attrs={"type": "date"})
        }

    #validare 1: telefonul are exact 10 cifre si incepe cu 07
    def clean_telefon(self):
        telefon = self.cleaned_data.get("telefon")
        if not re.match(r"^07\d{8}$", telefon):
            raise forms.ValidationError("Telefonul trebuie sa aiba 10 cifre si sa inceapa cu 07.")
        return telefon

    #validare 2: utilizatorul are cel putin 16 ani
    def clean_data_nasterii(self):
        data_nasterii = self.cleaned_data.get("data_nasterii")
        azi = date.today()
        varsta = azi.year - data_nasterii.year - ((azi.month, azi.day) < (data_nasterii.month, data_nasterii.day))
        if varsta < 16:
            raise forms.ValidationError("Trebuie sa ai cel putin 16 ani pentru a te inregistra.")
        return data_nasterii

    #validare 3: codul postal, daca e completat, are exact 6 cifre
    def clean_cod_postal(self):
        cod_postal = self.cleaned_data.get("cod_postal")
        if cod_postal and not re.match(r"^\d{6}$", cod_postal):
            raise forms.ValidationError("Codul postal trebuie sa aiba exact 6 cifre.")
        return cod_postal

    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()

            # intrarea in Profil se creeaza doar daca a fost completat macar un camp
            oras = self.cleaned_data.get("oras")
            adresa = self.cleaned_data.get("adresa")
            cod_postal = self.cleaned_data.get("cod_postal")

            if oras or adresa or cod_postal:
                Profil.objects.create(
                    utilizator=user,
                    oras=oras,
                    adresa=adresa,
                    cod_postal=cod_postal
                )
        return user
    
    
    
#lab6 - formularul de login
class CustomAuthenticationForm(AuthenticationForm):
    ramane_logat = forms.BooleanField(
        required=False,
        initial=False,
        label='Ramaneti logat'
    )

    def clean(self):
        cleaned_data = super().clean()
        ramane_logat = self.cleaned_data.get('ramane_logat')
        return cleaned_data
    
#lab6 - formularul de modificare a datelor 
class ModificareDateForm(forms.ModelForm):
    # campurile din Profil, adaugate separat ca la inregistrare
    oras = forms.CharField(max_length=50, required=False, label="Oras")
    adresa = forms.CharField(max_length=200, required=False, label="Adresa")
    cod_postal = forms.CharField(max_length=6, required=False, label="Cod postal")

    class Meta:
        model = CustomUser
        fields = ("first_name", "last_name", "email", "telefon", "data_nasterii", "tara")
        labels = {
            "first_name": "Prenume",
            "last_name": "Nume",
            "data_nasterii": "Data nasterii",
            "tara": "Tara"
        }
        widgets = {
            "data_nasterii": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")
        }

    # aceleasi validari ca la inregistrare
    def clean_telefon(self):
        telefon = self.cleaned_data.get("telefon")
        if not re.match(r"^07\d{8}$", telefon):
            raise forms.ValidationError("Telefonul trebuie sa aiba 10 cifre si sa inceapa cu 07.")
        return telefon

    def clean_data_nasterii(self):
        data_nasterii = self.cleaned_data.get("data_nasterii")
        azi = date.today()
        varsta = azi.year - data_nasterii.year - ((azi.month, azi.day) < (data_nasterii.month, data_nasterii.day))
        if varsta < 16:
            raise forms.ValidationError("Trebuie sa ai cel putin 16 ani.")
        return data_nasterii

    def clean_cod_postal(self):
        cod_postal = self.cleaned_data.get("cod_postal")
        if cod_postal and not re.match(r"^\d{6}$", cod_postal):
            raise forms.ValidationError("Codul postal trebuie sa aiba exact 6 cifre.")
        return cod_postal