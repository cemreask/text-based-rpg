import random

# starting dictionaries
creatures = {
    "player1": {"name": "Waiting...", "hp": 120, "attack": 10, "defense": 10, "weapon": "None"},
    "player2": {"name": "Waiting...", "hp": 120, "attack": 10, "defense": 10, "weapon": "None"},
    "boss": {"name": "Great Monster", "hp": 300, "attack": 30, "defense": 20}
}

weapons = {
    "Spear": {"flat_attack": 15, "crit_attack": 30, "defense": 5, "crit_chance": 65},
    "Heavy Sword": {"flat_attack": 25, "crit_attack": 40, "defense": 10, "crit_chance": 45},
    "Light Sword": {"flat_attack": 10, "crit_attack": 20, "defense": 5, "crit_chance": 75},
    "Bow": {"flat_attack": 20, "crit_attack": 35, "defense": 0, "crit_chance": 55}
}

weapon_list = list(weapons.keys())

# game entry
try: 
    player_count = int(input("Welcome. Please enter the number of players (1 or 2): "))
    
    if player_count not in [1, 2]:
        print("Invalid player count. Please enter 1 or 2.")
        player_count = 0
        
except ValueError: 
    print("Please enter a numeric value only!")
    player_count = 0

# single player system
if player_count == 1:
    
    print("\n--- Single player mode selected. ---")
    name = input("Enter the first player's name: ")
    creatures["player1"]["name"] = name
    
    print("\nOh no, a monster has appeared on the field. Quickly find a weapon and head out.")
    
    chosen_weapon = random.choice(weapon_list)
    
    print(f"You found a {chosen_weapon} on the ground!")
    
    creatures["player1"]["weapon"] = chosen_weapon
    creatures["player1"]["attack"] += weapons[chosen_weapon]["flat_attack"]
    creatures["player1"]["defense"] += weapons[chosen_weapon]["defense"]
    
    current_attack = creatures["player1"]["attack"]
    current_defense = creatures["player1"]["defense"]
    current_hp = creatures["player1"]["hp"]
    
    print(f"You chose your weapon. Your current stats: HP: {current_hp} , Attack: {current_attack} , Defense: {current_defense}")

    # attack phase
    print("\n=== BATTLE BEGINS! ===")
    
    while creatures["player1"]["hp"] > 0 and creatures["boss"]["hp"] > 0:
        
        input("\n[Press ENTER to attack!] ")

        crit = weapons[chosen_weapon]["crit_attack"] - weapons[chosen_weapon]["flat_attack"]
        crit_damage = creatures["player1"]["attack"] + crit
        
        import random
        
        # player attack
        chance = random.randint(1,100)
        
        if chance <= weapons[chosen_weapon]["crit_chance"]:
            
            creatures["boss"]["hp"] -= crit_damage
            print(f"\n{name} landed a critical hit! Dealt {crit_damage} damage.")
            print(f"\n{creatures['boss']['name']} has {creatures['boss']['hp']} HP left.")
        
        else:
            creatures["boss"]["hp"] -= creatures["player1"]["attack"]
            print(f"\nLanded a normal hit! Dealt {creatures['player1']['attack']} damage.")
            print(f"\n{creatures['boss']['name']} has {creatures['boss']['hp']} HP left.")

        if creatures["boss"]["hp"] <= 0:
                print(f"\nCongratulations {name}! You defeated the Great Monster!")
                break

        # boss attack
        monster_hit = random.randint(0,1)
        
        if monster_hit == 0:
            
            creatures["player1"]["hp"] -= creatures["boss"]["attack"]
            print(f"\n{creatures['boss']['name']} attacked! {name} took {creatures['boss']['attack']} damage.")
            print(f"\n{creatures['player1']['name']} has {creatures['player1']['hp']} HP left.")
        
        else:
            
            print(f"\n{creatures['boss']['name']} attacked but {name} managed to defend!")
            print(f"\n{creatures ['player1']['name']} has {creatures ['player1']['hp']} HP.")

        if creatures["player1"]["hp"] <= 0:
                print(f"\nUnfortunately the Great Monster won. {name} was defeated!")
                break
        


# two player system
elif player_count == 2:
    
    print("\n--- Two player mode selected. ---")
    name1 = input("Enter the first player's name: ")
    name2 = input("Enter the second player's name: ")
    
    creatures["player1"]["name"] = name1  
    creatures["player2"]["name"] = name2
    
    print("\nOh no, a monster has appeared on the field. Quickly choose your equipment and head out.")
    
    # first player choice
    print(f"\n[{creatures['player1']['name']}] random equipment being selected...")
    chosen_weapon1 = random.choice(weapon_list)
    print(f"You found a {chosen_weapon1} on the ground!")
          
    creatures["player1"]["weapon"] = chosen_weapon1
    creatures["player1"]["attack"] += weapons[chosen_weapon1]["flat_attack"]
    creatures["player1"]["defense"] += weapons[chosen_weapon1]["defense"]

    current_attack1 = creatures["player1"]["attack"]
    current_defense1 = creatures["player1"]["defense"]
    current_hp1 = creatures["player1"]["hp"]
    
    print(f"{name1} chose their weapon. Current stats: HP: {current_hp1} , Attack: {current_attack1} , Defense: {current_defense1}")

    # second player choice
    print(f"\n[{creatures['player2']['name']}] random equipment being selected...")
    chosen_weapon2 = random.choice(weapon_list)
    print(f"You found a {chosen_weapon2} on the ground!")
          
    creatures["player2"]["weapon"] = chosen_weapon2
    creatures["player2"]["attack"] += weapons[chosen_weapon2]["flat_attack"]
    creatures["player2"]["defense"] += weapons[chosen_weapon2]["defense"]

    current_attack2 = creatures["player2"]["attack"]
    current_defense2 = creatures["player2"]["defense"]
    current_hp2 = creatures["player2"]["hp"]
    
    print(f"{name2} chose their weapon. Current stats: HP: {current_hp2} , Attack: {current_attack2} , Defense: {current_defense2}")

    # attack phase
    print("\n=== BATTLE BEGINS! ===")
    
    while (creatures["player1"]["hp"] > 0 or creatures["player2"]["hp"] > 0) and creatures["boss"]["hp"] > 0:
        
        # player1 attack turn
        if creatures["player1"]["hp"] > 0:
            input(f"\n[{name1} press ENTER to attack!] ")
            
            crit1 = weapons[chosen_weapon1]["crit_attack"] - weapons[chosen_weapon1]["flat_attack"]
            crit_damage1 = creatures["player1"]["attack"] + crit1
            
            chance1 = random.randint(1, 100)
            
            if chance1 <= weapons[chosen_weapon1]["crit_chance"]:
                creatures["boss"]["hp"] -= crit_damage1
                print(f"\n{name1} landed a critical hit! Dealt {crit_damage1} damage.")
                print(f"{creatures['boss']['name']} has {creatures['boss']['hp']} HP left.")
            else:
                creatures["boss"]["hp"] -= creatures["player1"]["attack"]
                print(f"\n{name1} landed a normal hit! Dealt {creatures['player1']['attack']} damage.")
                print(f"{creatures['boss']['name']} has {creatures['boss']['hp']} HP left.")

            if creatures["boss"]["hp"] <= 0:
                print(f"\nCongratulations {name1}! You defeated the Great Monster!")
                break

        # player2 attack turn
        if creatures["player2"]["hp"] > 0:
            input(f"\n[{name2} press ENTER to attack!] ")
            
            crit2 = weapons[chosen_weapon2]["crit_attack"] - weapons[chosen_weapon2]["flat_attack"]
            crit_damage2 = creatures["player2"]["attack"] + crit2
            
            chance2 = random.randint(1, 100)
            
            if chance2 <= weapons[chosen_weapon2]["crit_chance"]:
                creatures["boss"]["hp"] -= crit_damage2
                print(f"\n{name2} landed a critical hit! Dealt {crit_damage2} damage.")
                print(f"{creatures['boss']['name']} has {creatures['boss']['hp']} HP left.")
            else:
                creatures["boss"]["hp"] -= creatures["player2"]["attack"]
                print(f"\n{name2} landed a normal hit! Dealt {creatures['player2']['attack']} damage.")
                print(f"{creatures['boss']['name']} has {creatures['boss']['hp']} HP left.")

            if creatures["boss"]["hp"] <= 0:
                print(f"\nCongratulations {name2}! You defeated the Great Monster!")
                break

        
        # boss attack turn
        survivors = []
        if creatures["player1"]["hp"] > 0:
            survivors.append("player1")
        if creatures["player2"]["hp"] > 0:
            survivors.append("player2")
            
        if survivors:
            target_player = random.choice(survivors)
            target_name = creatures[target_player]["name"]
            
            input(f"\n[{creatures['boss']['name']} is about to attack! Press ENTER...] ")
            monster_hit = random.randint(0, 1)
            
            if monster_hit == 0:
                
                boss_damage = creatures["boss"]["attack"] - creatures[target_player]["defense"]
                if boss_damage < 0:
                    boss_damage = 0
                    
                creatures[target_player]["hp"] -= boss_damage
                print(f"\n{creatures['boss']['name']} attacked! {target_name} took {boss_damage} damage.")
                print(f"{target_name}'s current HP: {max(0, creatures[target_player]['hp'])}")
            else:
                print(f"\n{creatures['boss']['name']} attacked but {target_name} managed to defend!")
                print(f"{target_name}'s current HP: {creatures[target_player]['hp']}")

        
        if creatures["player1"]["hp"] <= 0 and creatures["player2"]["hp"] <= 0:
            print(f"\nUnfortunately the Great Monster won. Both players were defeated!")
            break