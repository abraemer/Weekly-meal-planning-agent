from pathlib import Path
from dotenv import load_dotenv
import os
from smolagents import LiteLLMModel

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
DB_LOCATION = BASE_DIR / os.environ.get("DB_LOCATION")

envfile = BASE_DIR / ".env"
load_dotenv(envfile)

MODEL_TOKEN = os.environ.get("MODEL_TOKEN")
MODEL = os.environ.get("MODEL")
MODEL_PREFIX = os.environ.get("MODEL_PREFIX")
BASE_URL = os.environ.get("BASE_URL")

TRELLO_API_KEY = os.environ.get("TRELLO_API_KEY")
TRELLO_API_TOKEN = os.environ.get("TRELLO_API_TOKEN")
TRELLO_BOARD_ID = os.environ.get("TRELLO_BOARD_ID")
TRELLO_CARD_ID = os.environ.get("TRELLO_CARD_ID")


MODEL = LiteLLMModel(api_base=BASE_URL, model=MODEL_PREFIX + MODEL, api_key=MODEL_TOKEN, model_id=MODEL)

with open(DATA_DIR / "instructions.md") as f:
    global INSTRUCTIONS
    INSTRUCTIONS = f.read()
