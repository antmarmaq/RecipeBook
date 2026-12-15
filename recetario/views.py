import base64

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from django.db import transaction
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CustomRegisterForm, RecipeForm, RecipeIngredientFormSet
from .models import Profile, Recipe


def home(request):
    return render(request, "home.html")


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


@login_required
def create_recipe(request):
    if request.method == "POST":
        form = RecipeForm(request.POST, request.FILES)
        formset = RecipeIngredientFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                recipe = form.save(commit=False)
                recipe.user = request.user

                file = form.cleaned_data["image"]
                if file:
                    recipe.image_base64 = base64.b64encode(file.read()).decode("utf-8")
                    recipe.image_mime = file.content_type

                recipe.save()
                form.save_m2m()
                formset.instance = recipe
                formset.save()
            return redirect("view_recipe", recipe_id=recipe.id)
    else:
        form = RecipeForm()
        formset = RecipeIngredientFormSet()
    return render(request, "recipes/form.html", {"form": form, "formset": formset})


def recipe_image(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)
    if not recipe.image_base64:
        raise Http404("This recipe has no image")
    return HttpResponse(
        base64.b64decode(recipe.image_base64), content_type=recipe.image_mime
    )


# Listar recetas:
def list_recipes(request):
    """Muestra la lista de todas las recetas"""
    all_recipes = Recipe.objects.defer("image_base64").annotate(
        avg_rating=Avg("ratings__score")
    )
    return render(request, "recipes/list.html", {"recipes": all_recipes})


# Ver una receta:
def view_recipe(request, recipe_id):
    selected_recipe = get_object_or_404(
        Recipe.objects.defer("image_base64"), id=recipe_id
    )
    return render(request, "recipes/detail.html", {"recipe": selected_recipe})
