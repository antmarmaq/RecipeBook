from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import Recipe

# Nos aseguramos de controlar las imagenes subidas:
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_IMAGE_BYTES = 1000000  # 1Mb


class RecipeForm(forms.ModelForm):
    image = forms.FileField(required=False, label="Image")

    class Meta:
        model = Recipe
        fields = ["name", "instructions", "categories"]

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
