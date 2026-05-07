# Handles player setup and stats

def create_player(name):
    print("\n--- Choose Your Class ---")
    print("1. Warrior (High HP, High Defense)")
    print("2. Mage (High Attack, Low Defense)")
    print("3. Archer (Balanced Attack & Speed)")
    
    # Loop until a valid choice is made
    while True:
        choice = input("Enter the number of your choice: ")

        if choice == "1":
            player_class = "Warrior"
            player_hp    = 130
            player_atk   = 12
            player_def   = 8
            break # Exit the loop
        elif choice == "2":
            player_class = "Mage"
            player_hp    = 90
            player_atk   = 18
            player_def   = 3
            break # Exit the loop
        elif choice == "3":
            player_class = "Archer"
            player_hp    = 110
            player_atk   = 15
            player_def   = 5
            break # Exit the loop
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

    player = {
        "name":    name,
        "class":   player_class,
        "hp":      player_hp,
        "max_hp":  player_hp, # Added max_hp to help with healing later
        "atk":     player_atk,
        "def":     player_def,
        "gold":    20,
        "potions": 2,
    }

    return player