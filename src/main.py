from datetime import date
from smolagents import ToolCallingAgent
import sys
from lib.recipe_db import RecipeDatabase
from lib.tools import create_grocery_list, create_tool_cook_recipe, create_tool_get_ingredients_for_recipe

from config import DB_LOCATION, INSTRUCTIONS, MODEL


def main():
    db = RecipeDatabase(DB_LOCATION)
    tools = [create_grocery_list, create_tool_get_ingredients_for_recipe(db), create_tool_cook_recipe(db)]
    agent = ToolCallingAgent(tools=tools, model=MODEL, instructions=INSTRUCTIONS)

    additional_prompt_data = [db.get_prompt_data(), f"Today: {date.today()!s}"]
    agent.prompt_templates["system_prompt"] += "\n\n".join(additional_prompt_data)

    agent.run("")
    while True:
        prompt = input("> ")
        if not prompt.strip():
            break
        tries = 3
        while tries:
            try:
                tries -= 1
                agent.run(prompt, reset=False)
                break
            except Exception as e:
                print(e, file=sys.stderr)
    if db.change_tracker:
        print("Updating db with these changes:\n- " + "\n- ".join(db.change_tracker))
        db.save()


if __name__ == "__main__":
    main()
