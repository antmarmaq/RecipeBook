from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.forms import inlineformset_factory
from .models import Recipe, User, RecipeIngredient

# Nos aseguramos de controlar las imagenes subidas:
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_IMAGE_BYTES = 1000000  # 1Mb

RecipeIngredientFormSet = inlineformset_factory(
    Recipe,
    RecipeIngredient,
    fields=["ingredient", "quantity"],
    extra = 0,
    min_num=1,
    validate_min=True,
    can_delete=False
)

class RecipeForm(forms.ModelForm):
    image = forms.FileField(required=False, label="Image")

    class Meta:
        model = Recipe
        fields = ["name", "instructions", "categories"]  # noqa: RUF012
        widgets = {"categories": forms.CheckboxSelectMultiple}

    def clean_image(self):
        file = self.cleaned_data.get("image")
        if file:
            if file.contents_type not in ALLOWED_TYPES:
                raise forms.ValidationError(
                    "The image formast must be JPEG, PNG or WEBP"
                )
            if file.size > MAX_IMAGE_BYTES:
                raise forms.ValidationError(
                    "The image is too big, images must be under 1MB"
                )
        return file


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ["name"]  # noqa: RUF012


class CustomLoginForm(AuthenticationForm):
    error_messages = {  # noqa: RUF012
        "invalid_login": "Las credenciales no coinciden con ninguna cuenta.",
        "inactive": "Esta cuenta está desactivada.",
    }


class CustomRegisterForm(UserCreationForm):
    error_messages = {  # noqa: RUF012
        "password_mismatch": "Las contraseñas no coinciden.",
    }

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].error_messages = {
            "unique": "Ese nombre de usuario ya está ocupado.",
            "required": "Debes elegir un nombre de usuario.",
        }
