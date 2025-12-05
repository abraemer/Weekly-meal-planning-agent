# Disclaimer
This was just a fun little demo project to experiment with building an agent. Not intendend to be useful for anyone else.

# Weekly Meals Planner

An AI-powered meal planning assistant that helps you plan 2-3 weekly vegetarian/vegan meals through natural conversation.

## Overview

This project implements a conversational AI assistant specialized in vegetarian and vegan meal planning. The assistant guides users through selecting weekend and weekday meals, considering dietary preferences, recipe history, and leftover management. Once meals are selected, it automatically generates a grocery shopping list.

## Features

- **Conversational Interface**: Natural dialogue-based meal planning
- **Dietary Support**: Vegetarian and vegan meal options
- **Smart Suggestions**: Recipe recommendations based on history (avoids repeating meals from last 3 weeks)
- **Shopping List Integration**: Automatically creates grocery lists in Trello
- **Recipe Management**: Tracks when recipes were last cooked

## How It Works

1. The assistant starts by discussing weekend meal preferences (2 days)
2. Then moves to weekday meal planning (1-2 lunches)
3. Presents 3-4 diverse recipe options for each planning segment
4. Refines selections based on user feedback
5. Updates recipe database with cooking dates
6. Generates a Trello shopping list with all required ingredients

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment variables in `.env`:
   ```
   MODEL_TOKEN=your_api_token
   MODEL=your_model_name
   MODEL_PREFIX=model_prefix
   BASE_URL=your_api_base_url
   TRELLO_API_KEY=your_trello_api_key
   TRELLO_API_TOKEN=your_trello_api_token
   TRELLO_BOARD_ID=your_board_id
   TRELLO_CARD_ID=your_card_id
   ```

3. Run the application:
   ```bash
   python src/main.py
   ```

## Project Structure

- `src/main.py`: Entry point and main application logic
- `src/lib/recipe_db.py`: Recipe database management
- `src/lib/tools.py`: AI agent tools for ingredient lookup and cooking
- `src/lib/grocerylist.py`: Trello integration for shopping lists
- `src/config.py`: Configuration and environment variable loading
- `data/instructions.md`: AI assistant behavior guidelines
- `db/recipes.json`: Recipe database in JSON format

## Dependencies

- Python 3.8+
- smolagents
- python-dotenv
- pydantic
- trello
