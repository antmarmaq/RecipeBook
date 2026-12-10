from django.shortcuts import render, get_object_or_404
from .models import Profile, Category, Ingredient, Recipe, RecipeIngredient

# Listar recetas:
def list_recipes(request):
    """Muestra la lista de todas las recetas"""
    all_recipes = Recipe.objects.all()
    return render(request, 'list_recipes.html', {'recipes': all_recipes})

# Ver una receta:
def view_recipe(request, recipe_id):
    selected_recipe = get_object_or_404(Recipe, id=recipe_id)
    return render(request, 'view_recipe.html', {'recipe': selected_recipe})
