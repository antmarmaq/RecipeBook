from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.forms import inlineformset_factory

from .models import Category, Ingredient, Profile, Recipe, User


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name"]


class IngredientForm(forms.Modelform):
    class Meta:
        model = Ingredient
        fields = ["name"]


class RecipeForm(forms.ModelForm):
    file = forms.FileField(label="Select a file")

    class Meta:
        model = Recipe
        fields = ["name", "user", "categories", "ingredients", "instructions"]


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
    error_messages = {
        "invalid_login": "Your credentials do not match any existing account.",
        "inactive": "This account is deactivated.",
    }


class CustomRegisterForm(UserCreationForm):
    error_messages = {
        "password_mismatch": "The passwords do not match.",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].error_messages = {
            "unique": "This username is already taken.",
            "required": "You must choose a username.",
        }
