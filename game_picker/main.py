# MVP: Input my backlog → Pick 1 random game → Show name + est. playtime (hardcode first)
import random
from rich import print

games = ["Hollow Knight: Silksong","RESONANCE OF FATE","Sekiro: Shadows Die Twice","Kingdom Hearts III","Nioh ","Final Fantasy XX"]

games_picked = [
    
    {"name": "Hollow Knight: Silksong", "est_playtime": "50 hours"},
    {"name": "RESONANCE OF FATE", "est_playtime": "80 hours"},
    {"name": "Sekiro: Shadows Die Twice", "est_playtime": "30 hours"},
    {"name": "Kingdom Hearts III", "est_playtime": "40 hours"},
    {"name": "Nioh ", "est_playtime": "60 hours"},
    {"name": "Final Fantasy XX", "est_playtime": "50 hours"}
    
]

random_choice = random.choice(games_picked)
print(f"The winner is: [bold]{random_choice['name']}[/bold] with an estimated playtime of [blue]{random_choice['est_playtime']}[/blue].")
#print(f"Available games:", {games[0]})