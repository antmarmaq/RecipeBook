import base64

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Avg
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CustomRegisterForm, RecipeForm, RecipeIngredientFormSet
from .models import Profile, Recipe


def home(request):
    return render(request, "home.html")


# Ver perfil de usuario
@login_required
def view_profile(request):
    profile = get_object_or_404(Profile, user=request.user)
    my_recipes = request.user.recipes.defer("image_base64")
    return render(
        request, "profiles/detail.html", {"profile": profile, "recipes": my_recipes}
    )


def register(request):
    if request.method == "POST":
        form = CustomRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, name=user.username[:30])
            login(request, user)
            return redirect("home")
    else:
        form = CustomRegisterForm()
    return render(request, "registration/register.html", {"form": form})
