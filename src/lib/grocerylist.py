from trello import TrelloClient, Checklist
import datetime

from config import TRELLO_API_KEY, TRELLO_BOARD_ID, TRELLO_API_TOKEN, TRELLO_CARD_ID


def createGroceryList(items: list[str]) -> Checklist:
    client = TrelloClient(api_key=TRELLO_API_KEY, api_secret=TRELLO_API_TOKEN)
    board = client.get_board(TRELLO_BOARD_ID)
    card = board.get_card(TRELLO_CARD_ID)
    checklist = card.add_checklist(f"Einkauf {datetime.date.today()!s}", items)
    return checklist


if __name__ == "__main__":
    createGroceryList(["test item", "test item 2"])
