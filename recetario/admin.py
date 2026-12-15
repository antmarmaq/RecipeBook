from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import *

admin.site.register(User, UserAdmin)
admin.site.register(
    [Profile, Category, Ingredient, Recipe, RecipeIngredient, Rating, Comment, Report]
)


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "recipe", "reason", "created_at", "resolved")
    list_filter = ("resolved", "reason")
