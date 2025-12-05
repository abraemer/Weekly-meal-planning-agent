from smolagents import tool

from .recipe_db import RecipeDatabase
from .grocerylist import createGroceryList


@tool
def create_grocery_list(items: list[str]) -> None:
    """
    This tool creates a shopping list in an external app and returns nothing.
    Use only if the user has made their final choices for the week.

    Args:
        items: The items to put on the list.
    """
    createGroceryList(items)


def create_tool_get_ingredients_for_recipe(db: RecipeDatabase):
    @tool
    def get_ingredients_for_recipe(recipe: str) -> list[str]:
        """
        Use this tool to retrieve the list of ingredients for the given recipe.
        Take care to spell the recipe's name exactly as in the input.

        Args:
            recipe: The recipe for which to get the ingredients.
        """
        return db.get_ingredients_for_recipe(recipe) or []

    return get_ingredients_for_recipe


def create_tool_cook_recipe(db: RecipeDatabase):
    @tool
    def cook_recipe(recipe: str) -> None:
        """
        Indicate that the user want to cook the recipe.
        Use this on every recipe the user decided on to update the timestamp when it was last cooked.
        Take care to spell the recipe's name exactly as in the input.

        Args:
            recipe: The recipe for which to get the ingredients.
        """
        db.cook_recipe(recipe)

    return cook_recipe
