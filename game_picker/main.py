# MVP: Input my backlog → Pick 1 random game → Show name + est. playtime (hardcode first)
import random
from rich import print
import json

with open("games.json", "r") as f:
    games_picked = json.load(f)


random_choice = random.choice(games_picked)
print(f"The winner is: [bold]{random_choice['game_name']}[/bold] with an estimated playtime of [blue]{random_choice['all_styles_playtime']}[/blue].")
#print(f"Available games:", {games[0]})