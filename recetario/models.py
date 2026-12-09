from django.db import models
from django.conf import settings
import uuid
from django.contrib.auth.models import AbstractUser

# Voy a crear mi propio modelo para asignar uuids en lugar de los ids standar de django:
class BaseModel(models.Model):
    """Modelo del que todos los demás modelos heredan el campo de id usando un uuid"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    class Meta:
        abstract=True # Le dice a django que esto es una plantilla y no una table

# Definimos un nuevo usuario que utilice uuid y lo conectamos al usuario que Django ya trae:
class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)


# Create your models here.
class Profile(BaseModel):
    """tabla de perfiles de usuarios"""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    name = models.CharField(max_length=30)

    def __str__(self):
        return self.user
    

class Category(BaseModel):
    name = models.CharField(max_length=20)

    def __str__(self):
        return self.name

class Ingredient(BaseModel):
    name = models.CharField(max_length=30)

    def __str__(self):
        return self.name

class Recipe(BaseModel):
    name = models.CharField(max_length=50)
    instructions = models.TextField()
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="recipes"
    )
    categories = models.ManyToManyField(Category, related_name="recipes", blank=True) #Una receta puede no tener categorías
    ingredients = models.ManyToManyField(Ingredient, through="RecipeIngredient", related_name="recipes")
    saved_by = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="saved_recipes", blank=True) #ya que puede haber recetas que nadie haya guardado

    def __str__(self):
        return self.name
    
class RecipeIngredient(BaseModel):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE)
    quantity = models.CharField(max_length=20)

    # Nos aseguramos de que cada ingrediente solo pueda añadirse una vez
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["recipe", "ingredient"], name="unique_recipe_ingredient"
            )
        ]