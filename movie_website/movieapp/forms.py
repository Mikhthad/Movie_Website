from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Movie


class CustomerUserCreationForm(UserCreationForm):
    first_name = forms.CharField(max_length=100,required=True)
    last_name = forms.CharField(required=True,max_length=100)
    email = forms.EmailField(required=True)

    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput,
        help_text=''
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput,
        help_text=''
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

        help_texts = {
            'username':'',
            'first_name':'',
            'last_name':'',
            'email':'',
        }

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name','last_name','email']

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title','poster','description','release_date','actors','rating','category','trailer_link']
        widgets = {'release_date':forms.DateInput(attrs={'type':'date'})}

class MovieUpdate(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title','poster','description','release_date','actors','rating','category','trailer_link']
        widgets = {'release_date': forms.DateInput(attrs={'type':'date'})}