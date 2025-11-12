import json
import time

from howlongtobeatpy import HowLongToBeat



games_picked = [
    
    {"name": "Hollow Knight: Silksong"},
    {"name": "RESONANCE OF FATE"},
    {"name": "Sekiro: Shadows Die Twice"},
    {"name": "Kingdom Hearts III"},
    {"name": "Nioh "},
    {"name": "Final Fantasy XX"},
    {"name": "The Legend of Zelda: Breath of the Wild"},
    {"name": "Lost Eidolons"},
    {"name": "Elden Ring"},
    {"name": "Robocop: Rogue City"},
    {"name": "Have a Nice Death"},
    {"name": "Afterimage"},
    {"name": "Prey"},
    {"name": "Ori and the Will of the Wisps"},
    {"name": "warhammer 40,000: Rogue Trader"},
    {"name": "Doom 2016"},
    {"name": "Kingdoms of Amalur: Re-Reckoning"},
    {"name": "Kingdomcome: Deliverance"},
    {"name": "Death Stranding"},
    {"name": "Spyro Reignited Trilogy"},
    {"name": "Crash Bandicoot N. Sane Trilogy"},
    {"name": "Detroit: Become Human"},
    {"name": "Guardians of the Galaxy"},
    {"name": "Control"},
    {"name": "Days Gone"},
    {"name": "Devil May Cry 5"},
    {"name": "Ninja Gaiden: Master Collection"},
    {"name": "Ni no kuni: Wrath of the White Witch Remastered"},
    {"name": "Record of Lodoss War: Deedlit in Wonder Labyrinth"},
    {"name": "The Vagrant"},
    {"name": "Planetscape: Torment"},
    {"name": "Spiritfarer"},
    {"name": "The Evil Within"},
    {"name": "Sleepin Dogs"},
    {"name": "Alice: Madness Returns"},
    {"name": "ASTLIBRA Revision"},
    {"name": "Bio Hazard"},
    {"name": "Koudelka"},
    {"name": "Metal Gear Solid"},
    {"name": "Parasite Eve"},
    {"name": "Valkyrie Profile"},
    {"name": "Castlevania - Symphony of the Night"},
    {"name": "CTR - Crash Team Racing"},
    {"name": "Dino Crisis"},
    {"name": "Driver - You Are the Wheelman"},
    {"name": "MediEvil"},
    {"name": "Resident Evil"},
    {"name": "Silent Hill"},
    {"name": "Spider-Man"},
    {"name": "Mortal Kombat: Shaolin Monks"},
    {"name": "Valkyrie Profile 2: Silmeria"},
    {"name": "Shadow Hearts"},
    {"name": "Clock Tower"},
    {"name": "Castlevania: Curse of Darkness"},
    {"name": "Kuon"},
    {"name": "Haunting Ground"},
    {"name": "Rule of Rose"},
    {"name": "Michigan: Report from Hell"},
    {"name": "Beyond Good & Evil"},
    {"name": "BloodRayne"},
    {"name": "Dirge of Cerberus: Final Fantasy VII"},
    {"name": "Fatal Frame"},
    {"name": "Manhunt"},
    {"name": "Dead or Alive"},
    {"name": "Sly Cooper"},
    {"name": "Silent Hill"},
    {"name": "Prince of Persia"},
    {"name": "Onimusha"},
    {"name": "ICO"},
    {"name": "God of War"},
    {"name": "Metal Gear Solid 2: Sons of Liberty"}
    
]
games_api_list = []

for i in range(len(games_picked)):
    game_name = games_picked[i]["name"]
    print(f"Fetching playtime data for: {game_name} ...")

    try:
        result = HowLongToBeat().search(game_name)
    except Exception as e:
        print(f"❌ Error fetching '{game_name}': {e}")
        continue

    if not result:
        print(f"⚠️ No results found for '{game_name}' (maybe timeout or no match)")
        continue

    for game in result:
        games_api_list.append({
            "game_name": game.game_name, 
            "review_score": game.review_score,
            "main_story_playtime": game.main_story,
            "main_extra_playtime": game.main_extra,
            "completionist_playtime": game.completionist,
            "all_styles_playtime": game.all_styles,
        })

    # 💤 small delay to avoid rate-limit
    time.sleep(5)

with open("games.json", "w") as f:
    json.dump(games_api_list, f, indent=4)