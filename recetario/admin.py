from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Profile, Category, Ingredient, Recipe, RecipeIngredient

admin.site.register(User, UserAdmin)
admin.site.register([Profile, Category, Ingredient, Recipe, RecipeIngredient])
