from django.core.management.base import BaseCommand

from recetario.models import Category, Ingredient

CATEGORIES = [
    "Breakfast",
    "Brunch",
    "Lunch",
    "Dinner",
    "Appetizer",
    "Soup",
    "Salad",
    "Main course",
    "Side dish",
    "Dessert",
    "Snack",
    "Drink",
    "Vegetarian",
    "Vegan",
    "Gluten-free",
    "Seafood",
    "Baking",
    "Quick & easy",
]

INGREDIENTS = [
    # Vegetables
    "Onion",
    "Garlic",
    "Tomato",
    "Potato",
    "Sweet potato",
    "Carrot",
    "Bell pepper",
    "Zucchini",
    "Eggplant",
    "Cucumber",
    "Lettuce",
    "Spinach",
    "Broccoli",
    "Cauliflower",
    "Mushroom",
    "Corn",
    "Peas",
    "Green beans",
    "Cabbage",
    "Leek",
    "Celery",
    "Pumpkin",
    "Avocado",
    # Fruit
    "Lemon",
    "Lime",
    "Orange",
    "Apple",
    "Banana",
    "Strawberry",
    "Blueberry",
    "Grapes",
    "Pineapple",
    "Mango",
    "Peach",
    "Raisins",
    # Meat, fish and eggs
    "Chicken breast",
    "Chicken thigh",
    "Beef",
    "Ground beef",
    "Pork",
    "Bacon",
    "Ham",
    "Sausage",
    "Turkey",
    "Salmon",
    "Tuna",
    "Cod",
    "Shrimp",
    "Egg",
    # Dairy
    "Milk",
    "Butter",
    "Cream",
    "Yogurt",
    "Cheese",
    "Parmesan",
    "Mozzarella",
    "Cheddar",
    "Feta",
    "Cream cheese",
    # Pantry
    "Flour",
    "Sugar",
    "Brown sugar",
    "Salt",
    "Black pepper",
    "Olive oil",
    "Vegetable oil",
    "Vinegar",
    "Soy sauce",
    "Honey",
    "Rice",
    "Pasta",
    "Spaghetti",
    "Bread",
    "Breadcrumbs",
    "Oats",
    "Lentils",
    "Chickpeas",
    "Black beans",
    "Tomato sauce",
    "Canned tomatoes",
    "Chicken stock",
    "Baking powder",
    "Baking soda",
    "Vanilla extract",
    "Cocoa powder",
    "Chocolate",
    "Mustard",
    "Mayonnaise",
    "Ketchup",
    "Peanut butter",
    "Almonds",
    "Walnuts",
    # Herbs and spices
    "Parsley",
    "Basil",
    "Oregano",
    "Thyme",
    "Rosemary",
    "Cilantro",
    "Mint",
    "Bay leaf",
    "Paprika",
    "Cumin",
    "Cinnamon",
    "Chili flakes",
    "Turmeric",
    "Ginger",
    "Nutmeg",
]


class Command(BaseCommand):
    help = "Adds a basic set of categories and ingredients (safe to run several times)."

    def handle(self, *args, **options):
        new_categories = sum(
            Category.objects.get_or_create(name=name)[1] for name in CATEGORIES
        )
        new_ingredients = sum(
            Ingredient.objects.get_or_create(name=name)[1] for name in INGREDIENTS
        )
        self.stdout.write(
            self.style.SUCCESS(
                f"Done: {new_categories} new categories, {new_ingredients} new ingredients."
            )
        )
