import base64

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Avg
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CustomRegisterForm, ProfilenameForm, UsernameForm
from .models import Profile, Recipe


def home(request):
    return render(request, "home.html")


def view_recipes_list(request):
    all_recipes = (
        Recipe.objects.defer("image_base64")
        .select_related("user")
        .annotate(avg_rating=Avg("ratings__score"))
    )
    return render(request, "recipes/list.html", {"recipes": all_recipes})


def view_recipe_detail(request, recipe_id):
    selected_recipe = get_object_or_404(Recipe, id=recipe_id)
    return render(request, "recipes/detail.html", {"recipe": selected_recipe})


def view_show_image(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)
    if recipe.image_base64:
        content_bytes = base64.b64decode(recipe.image_base64)
        return HttpResponse(content_bytes, content_type=recipe.image_mime)
    else:
        return HttpResponse("This recipe doesn't have an image", status=404)


# Ver perfil de usuario
@login_required
def view_profile(request):
    # Cambiamos la estrategia para que los superusuarios o usuarios creados por ellos creen un perfil automaticamente
    # get_or_create devuelve una tupla de la cual solo necesitamos el primer valor
    profile, _ = Profile.objects.get_or_create(
        user=request.user, defaults={"name": request.user.username[:30]}
    )
    my_recipes = request.user.recipes.defer("image_base64")
    return render(
        request, "profiles/detail.html", {"profile": profile, "recipes": my_recipes}
    )


# Editar perfil
@login_required
def edit_profile(request):
    profile = get_object_or_404(Profile, user=request.user)
    if request.method == "POST":
        user_form = UsernameForm(request.POST, instance=request.user)
        profile_form = ProfilenameForm(request.POST, instance=profile)
        if user_form.is_valid() and profile_form.is_valid():
            with transaction.atomic():
                user_form.save()
                profile_form.save()
                return redirect("view_profile")
    else:
        user_form = UsernameForm(instance=request.user)
        profile_form = ProfilenameForm(instance=profile)
    return render(
        request,
        "profiles/form.html",
        {"user_form": user_form, "profile_form": profile_form},
    )


# Registrarse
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
