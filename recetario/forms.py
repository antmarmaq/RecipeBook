from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.forms import inlineformset_factory

from .models import Recipe, RecipeIngredient, User

# Nos aseguramos de controlar las imagenes subidas:
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_IMAGE_BYTES = 1000000  # 1Mb

RecipeIngredientFormSet = inlineformset_factory(
    Recipe,
    RecipeIngredient,
    fields=["ingredient", "quantity"],
    extra=0,
    min_num=1,
    validate_min=True,
    can_delete=False,
)


class UsernameForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["username"]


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
