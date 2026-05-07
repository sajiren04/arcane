# Handles the shop between battles

def open_shop(player):
    print()
    print("==============================")
    print("           SHOP")
    print("==============================")

    while True:
        print(f"  Your Gold: {player['gold']}")
        print()
        print("  1. Buy Potion      (10 gold) - Heal 30 HP")
        print("  2. Upgrade Attack  (20 gold) - +3 ATK")
        print("  3. Upgrade Defense (20 gold) - +2 DEF")
        print("  4. Leave Shop")
        print()

        shop_choice = input("  > ")

        if shop_choice == "1":
            if player["gold"] >= 10:
                player["gold"]    -= 10
                player["potions"] += 1
                print("  You bought a potion!")
            else:
                print("  Not enough gold!")

        elif shop_choice == "2":
            if player["gold"] >= 20:
                player["gold"] -= 20
                player["atk"]  += 3
                print(f"  Attack upgraded! ATK is now {player['atk']}.")
            else:
                print("  Not enough gold!")

        elif shop_choice == "3":
            if player["gold"] >= 20:
                player["gold"] -= 20
                player["def"]  += 2
                print(f"  Defense upgraded! DEF is now {player['def']}.")
            else:
                print("  Not enough gold!")

        elif shop_choice == "4":
            print("  You leave the shop.")
            break

        else:
            print("  Invalid choice.")

        print()