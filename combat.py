# Handles the fight between player and a monster

import random

def run_combat(player, monster):
    monster_hp = monster["hp"]

    print("==============================")
    print(f"  A {monster['name']} appears!")
    print("==============================")

    while player["hp"] > 0 and monster_hp > 0:

        # Show stats
        print()
        print(f"  {monster['name']} HP: {monster_hp}")
        print(f"  Your HP:      {player['hp']}")
        print(f"  Your Potions: {player['potions']}")
        print(f"  Your Gold:    {player['gold']}")
        print()

        # Show options
        print("  Choose an action:")
        print("  1. Attack")
        print("  2. Defend  (take less damage this turn)")
        print("  3. Use Potion")
        print("  4. Escape")
        print()

        action = input("  > ")

        # Attack
        if action == "1":
            damage = random.randint(player["atk"] - 3, player["atk"] + 3)
            monster_hp -= damage
            print(f"  You attack for {damage} damage!")
            print(f"  {monster['name']} HP: {max(0, monster_hp)}")

        # Defend
        elif action == "2":
            reduced = max(1, monster["atk"] - player["def"] - 2)
            player["hp"] -= reduced
            print(f"  You defend! Damage reduced to {reduced}.")
            print(f"  Your HP: {player['hp']}")
            print()
            continue   # skip enemy attack this turn

        # Use Potion
        elif action == "3":
            if player["potions"] > 0:
                player["hp"]      += 30
                player["potions"] -= 1
                print(f"  You used a potion and healed 30 HP!")
                print(f"  Your HP: {player['hp']}")
            else:
                print("  No potions left!")

        # Escape
        elif action == "4":
            if random.randint(1, 2) == 1:
                print("  You escaped!")
                return "escaped"
            else:
                print("  Escape failed!")

        else:
            print(f"  {player['name']} hesitates...")

        # Check if monster is dead
        if monster_hp <= 0:
            print()
            print(f"  You defeated the {monster['name']}!")
            print(f"  You earned {monster['gold']} gold!")
            player["gold"] += monster["gold"]
            return "win"

        # Enemy attacks back
        enemy_damage = max(1, monster["atk"] - (player["def"] // 2))
        player["hp"] -= enemy_damage
        print(f"  {monster['name']} attacks you for {enemy_damage} damage!")
        print(f"  Your HP: {player['hp']}")

        # Check if player is dead
        if player["hp"] <= 0:
            print()
            print(f"  You have been defeated by the {monster['name']}...")
            return "lose"

    return "lose"