from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.forms import inlineformset_factory

from .models import Profile, Recipe, RecipeIngredient, User

# Nos aseguramos de controlar las imagenes subidas:
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_IMAGE_BYTES = 1000000  # 1Mb


class UsernameForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["username"]
        labels = {"username": "Login username"}


class ProfilenameForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["name"]
        labels = {"name": "Display name"}


class CustomLoginForm(AuthenticationForm):
    error_messages = {  # noqa: RUF012
        "invalid_login": "Your credentials do not match any existing account.",
        "inactive": "This account is deactivated.",
    }


class CustomRegisterForm(UserCreationForm):
    error_messages = {  # noqa: RUF012
        "password_mismatch": "The passwords do not match.",
    }

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].error_messages = {
            "unique": "This username is already taken.",
            "required": "You must choose a username.",
        }
