from django.shortcuts import render
from django.http import Http404
def home_view(request):
    return render(request, 'calculator/home.html')

# Данные рецептов
RECIPES = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 100,
        'сыр, г': 50,
        'масло, ст.л.': 1,
        'соль, ч.л.': 0.5,
    },
    'buter': {
        'хлеб, ломтик': 2,
        'масло, г': 20,
        'колбаса, г': 50,
        'сыр, г': 20,
    },
}


def recipe_view(request, dish_name):
    recipe = RECIPES.get(dish_name)

    if recipe is None:
        raise Http404(f"Рецепт для '{dish_name}' не найден")

    servings = request.GET.get('servings')
    if servings is None:
        servings = 1
    else:
        try:
            servings = int(servings)
        except ValueError:
            servings = 1

    scaled_recipe = {}
    for ingredient, amount in recipe.items():
        scaled_recipe[ingredient] = amount * servings

    context = {
        'recipe': scaled_recipe,
        'dish_name': dish_name,
        'servings': servings,
    }

    return render(request, 'calculator/recipe.html', context)


def omlet_view(request):
    return recipe_view(request, 'omlet')


def pasta_view(request):
    return recipe_view(request, 'pasta')


def buter_view(request):
    return recipe_view(request, 'buter')