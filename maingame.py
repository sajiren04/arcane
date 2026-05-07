# Main file - run this to start the game

from player   import create_player
from monster import get_monsters
from combat   import run_combat
from shop     import open_shop

# ---- INTRO -------------------------------------------------

print("============================")
print("    ARCANE  ")
print("============================")
print()

player_name = input("Enter your name: ")

print()
print("Choose your class:")
print("1. Warrior  (HP: 130, ATK: 12, DEF: 8)")
print("2. Mage     (HP: 90,  ATK: 18, DEF: 3)")
print("3. Archer   (HP: 110, ATK: 15, DEF: 5)")
print()

choice = input("Enter 1, 2, or 3: ")


player = create_player(player_name, choice)

print()
print(f"Welcome, {player['name']} the {player['class']}!")
print()

# ---- GAME LOOP ---------------------------------------------

monsters = get_monsters()

for monster in monsters:

    result = run_combat(player, monster)

    if result == "escaped":
        print()
        print("Game Over - You ran away.")
        break

    if result == "lose":
        break

    # Open shop after each win (except after the last monster)
    if monster != monsters[-1]:
        open_shop(player)

# ---- ENDING ------------------------------------------------

print()
print("==============================")
print("         GAME OVER")
print("==============================")

if player["hp"] > 0:
    print(f"  Congratulations, {player['name']}!")
    print(f"  You cleared the dungeon!")
    print(f"  Final Gold: {player['gold']}")
else:
    print(f"  {player['name']} has fallen.")
    print("  Better luck next time!")

print("==============================")