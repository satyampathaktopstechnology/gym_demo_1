from django import forms
from .models import Registration
from .models import Contact
from django.contrib.auth.models import User

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['full_name', 'email', 'phone', 'membership']

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'


# class RegistrationForm(forms.ModelForm):
#     class Meta:
#         model = Registration
#         fields = ['membership']


class SignupForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']