import json
from pathlib import Path
from pydantic import BaseModel, TypeAdapter
from typing import List
from datetime import date, datetime


class Recipe(BaseModel):
    recipe_name: str
    original_recipe_name: str
    ingredients: List[str]
    spices: List[str]
    last_cooked: None | date = None


class RecipeDatabase:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.change_tracker = []
        with open(path) as f:
            data: list = json.load(f)
            self.data = [Recipe.model_validate(recipe) for recipe in data]

    def _format_recipe_for_prompt(self, recipe: Recipe) -> str:
        return f"- {recipe.recipe_name} (last used: {recipe.last_cooked or 'unknown'})"

    def get_prompt_data(self):
        "Give a summary of the data to be included in the initial prompt"
        return "# Recipe list\n" + "\n".join(self._format_recipe_for_prompt(r) for r in self.data)

    def _find_recipe_by_name(self, recipe_name: str) -> Recipe | None:
        matching_recipes = [recipe for recipe in self.data if recipe.recipe_name == recipe_name]
        if not matching_recipes:
            return None
        else:
            return matching_recipes[0]

    def get_ingredients_for_recipe(self, recipe_name: str) -> list[str] | None:
        "Look up ingredients for the given recipe. Return None if recipe was not found."
        recipe = self._find_recipe_by_name(recipe_name)
        if not recipe:
            return None
        return recipe.ingredients

    def cook_recipe(self, recipe_name: str) -> None:
        "Set date when a recipe was last cooked to today"
        recipe = self._find_recipe_by_name(recipe_name)
        if recipe:
            recipe.last_cooked = date.today()
            self.change_tracker.append(f"Planned to cook {recipe.recipe_name}")

    def save(self):
        "Save db to file"
        if self.path.exists():
            timestamp = datetime.now().isoformat("T", "seconds")
            backup = self.path.parent / (self.path.name + "-" + timestamp)
            self.path.rename(backup)
        list_adapter = TypeAdapter(list[Recipe])
        with open(self.path, "wb") as out:
            out.write(list_adapter.dump_json(self.data, indent=2))
