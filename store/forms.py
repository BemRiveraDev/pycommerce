from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email'] # Only ask for username and email

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make the email field optional and change the label
        self.fields['email'].required = False
        self.fields['email'].label = "Email (optional)"