import base64

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Avg
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategoryForm, CustomRegisterForm, ProfilenameForm, UsernameForm, RecipeForm
from .models import Category, Ingredient, Profile, Recipe


def view_home(request):
    """Vista de la pantalla de inicio."""
    return render(request, "home.html")

# VISTAS DE LAS CATEGORÍAS:



# VISTAS DE LAS RECETAS:
def view_recipes_list(request):
    """Vista de la lista de todas las recetas"""
    all_recipes = (
        Recipe.objects.defer("image_base64")
        .select_related("user")
        .annotate(avg_rating=Avg("ratings__score"))
    )
    return render(request, "recipes/list.html", {"recipes": all_recipes})


def view_recipe_detail(request, recipe_id):
    """Vista que muestra los detalles de una receta en concreto por su id"""
    selected_recipe = get_object_or_404(Recipe, id=recipe_id)
    return render(request, "recipes/detail.html", {"recipe": selected_recipe})


def view_show_image(request, recipe_id):
    """Vista de la imagen de una receta"""
    recipe = get_object_or_404(Recipe, id=recipe_id)
    if recipe.image_base64:
        content_bytes = base64.b64decode(recipe.image_base64)
        return HttpResponse(content_bytes, content_type=recipe.image_mime)
    else:
        return HttpResponse("This recipe doesn't have an image", status=404)


@login_required
def view_new_recipe(request):
    if request.method == "POST":
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            instance = form.save(commit=False)

            uploaded_file = request.FILES['file']
            file_bytes = uploaded_file.read()
            base64_str =    base64.b64encode(file_bytes).decode('utf-8')

            instance.base64_content = base64_str
            instance.image_mime = uploaded_file.content_type
            instance.save()
            return redirect('home')

    else:
        form = RecipeForm()

    return render(request, 'recipes/form.html', {'form': form})
        

# VISTAS DEL PERFIL:
@login_required
def view_profile(request):
    """Vista del perfil de usuario, crea el perfil asociado al usuario si no tiene uno"""
    profile, _ = Profile.objects.get_or_create(
        user=request.user, defaults={"name": request.user.username[:30]}
    )
    my_recipes = request.user.recipes.defer("image_base64")
    return render(
        request, 'profiles/detail.html', {'profile': profile, 'recipes': my_recipes}
    )


@login_required
def edit_profile(request):
    """Vista de la página de edición del perfil"""
    profile = get_object_or_404(Profile, user=request.user)
    if request.method == "POST":
        user_form = UsernameForm(request.POST, instance=request.user)
        profile_form = ProfilenameForm(request.POST, instance=profile)
        if user_form.is_valid() and profile_form.is_valid():
            with transaction.atomic():
                user_form.save()
                profile_form.save()
                return redirect('view_profile')
    else:
        user_form = UsernameForm(instance=request.user)
        profile_form = ProfilenameForm(instance=profile)
    return render(
        request,
        'profiles/form.html',
        {'user_form': user_form, 'profile_form': profile_form},
    )


# VISTAS DEL REGISTRO
def register(request):
    """Vista de la pagina de registro"""
    if request.method == "POST":
        form = CustomRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, name=user.username[:30])
            login(request, user)
            return redirect('home')
    else:
        form = CustomRegisterForm()
    return render(request, 'registration/register.html', {'form': form})
