import random
import sys

class Player:
    def __init__(self, name):
        self.name = name
        self.position = [0,0] # starting position
        self.char_level = 125.5
        self.char_magic_level = 30
        self.char_class = 'Mage'
        self.char_health = 100
        self.battle_potion_active = False
        self.battle_potion_kills_left = 0
        self.quest_started = False
        self.quest_finished = False
        self.char_inventory = {
            'Gold': 100,
            'Knife': 1,
            'Tinderbox': 1,
        }

    # Method to handle battle potions
    def use_battle_potion(self):
        # Check if player already has a potion active
        if self.battle_potion_active:
            print("[PLAYER]: You are already have an active potion.")
            return False
        
        if self.char_inventory.get("Battle Potion", 0) > 0:
            self.char_inventory["Battle Potion"] -= 1
            if self.char_inventory["Battle Potion"] == 0:
                del self.char_inventory["Battle Potion"]

            #Activate buff
            self.battle_potion_active = True
            self.battle_potion_kills_left = 10

            print("\n[POTION]: You drink the Battle Potion! Your magical power surges, granting a +50 bonus to combat effectiveness for 10 kills!")
            return True
        else:
            print("\n[POTION]: You don't have a Battle Potion.")
            return False

    # Set the player position
    def set_position(self, new_pos):
        self.position = new_pos
        print(f"\n---> Player moved to {self.position} <---")

    # Helper function to return player health and inventory
    def __str__(self):
        potion_status = "Inactive"
        if self.battle_potion_active:
            potion_status = f"Active ({self.battle_potion_kills_left} kills left)"
            
        return (f"Health: {self.char_health}, "
                f"Inventory: {self.char_inventory}, "
                f"Quest Started: {self.quest_started}, "
                f"Quest Finished: {self.quest_finished}, "
                f"Battle Potion Status: {potion_status}")

# Quest journal method
def quest_journal(player):
    if player.quest_finished:
        return f"Quest Completed."
    elif player.char_inventory.get("Scroll", 0) >= 1:
        return f"Perhaps you should talk to Hans about the scroll you obtained from the trader."
    elif player.quest_started and player.char_inventory.get("Key", 0) >= 1:
        return f"Perhaps you should find somewhere to use this key."
    elif player.quest_started:
        return f"You should look for the trader to retrieve the magic scroll.If you haven't yet, talk to Hans to obtain a key."
    else:
        return f"Quest not started."

# Define a class for Combat NPCs
class CombatNpc:
    # Example of Class Attribute (belong to the class and shared by all objects)
    attackable_npc = True
    def __init__(self, name, health, max_hit):
        # Define Instance Attributes (unique to each object)
        self.name = name
        self.health = health
        self.max_hit = max_hit
        # Define NPC position
        self.position = None
    

#quest npc class and interaction logic
class Npc:
    def __init__(self, player):
        self.npc_name = 'Hans'
        self.npc_dialouge1 = f'[HANS]: Hello {player.name}. I have a quest for you.'
        self.npc_dialouge2 = f'[HANS]: Can you visit the Trader to the west and bring me back a magic scroll?'
        self.npc_dialouge3 = f'[HANS]: You will probably need some gold and the door key. Here, this should be enough'
        self.npc_dialouge4 = f'{self.npc_name} has given {player.name} 25 gold and a door key'
        self.npc_dialouge5 = f'Hello again {player.name}. Thanks for your help with my quest.'
    def start_quest(self, player):
        if player.quest_finished:
            print(self.npc_dialogue5)
        else:
            player.quest_started = True
            player.char_inventory["Gold"] += 25
            player.char_inventory["Key"] = 1
            print(self.npc_dialouge1)
            print(self.npc_dialouge2)
            print(self.npc_dialouge3)
            print(self.npc_dialouge4)
    def complete_quest(self, player):
        if player.quest_started and player.char_inventory.get("Magic Scroll", 0) > 0:
            player.quest_finished = True
            player.char_inventory.pop("Magic Scroll")
            print(f"Thanks {player.name} for your help. Please accept this potion as a show of gratitude.")
            player.char_inventory["Battle Potion"] = 1            

#trader npc
class Trader:
    def __init__(self, player):
        self.npc_name = 'Trader'
        self.scroll_sold = False # Simplified handling of scroll duplicating
        self.shop_inventory = {
            "Health Potion": {
                "cost": 50,
                "stock": 10
            },
            "Magic Scroll" : {
                "cost": 25,
                "stock": 1
            }
        }
    
    def display_inventory(self):
        """Prints the list of items for sale."""
        print("\n--- TRADER'S SHOP ---")
        print("{:<20} {:<8} {:<8}".format("Item", "Cost", "Stock"))
        print("-" * 36)
        
        for item_name, data in self.shop_inventory.items():
            print("{:<20} {:<8} {:<8}".format(item_name, data["cost"], data["stock"]))
            
        print("-" * 36)
        print("Available Commands: BUY [Item Name], LEAVE")

    def handle_trade(self, player, item_name):
        item_data = self.shop_inventory.get(item_name)

        if not item_data:
            print(f"[TRADER]: I don't sell '{item_name}'.")
            return
        
        cost = item_data["cost"]
        stock = item_data["stock"]

        # 1. Check Stock
        if stock <= 0:
            print(f"[TRADER]: I'm afraid I'm all out of {item_name}.")
            return
        
        # 2. Check Player Gold
        if player.char_inventory.get("Gold", 0) < cost:
            print(f"[TRADER]: You lack the {cost} gold required for {item_name}.")
            return
        
        # 3. Successful Transaction

        # Deduct Gold
        player.char_inventory["Gold"] -= cost

        # Add item to player inventory
        player.char_inventory[item_name] = player.char_inventory.get(item_name, 0) + 1

        # Deduct Stock
        item_data["stock"] -= 1

        print(f"[TRADER]: Thank you for your purchase! You bought 1x {item_name} for {cost} gold.")
        print(f"Remaining Gold: {player.char_inventory['Gold']}")

        # Scroll Logic
        if item_name == "Magic Scroll":
            self.scroll_sold = True
            print("\n[QUEST UPDATE]: The Magic Scroll is now safely in your possession!")

    def interact(self, player):
        """The main interaction loop with the Trader."""
        print("\n[TRADER]: Welcome to my humble shop. Take a look!")
        
        while True:
            self.display_inventory()
            
            user_input = input("What do you want to do? ").upper().strip().split(' ', 1)
            command = user_input[0]
            
            if command == "LEAVE":
                print("[TRADER]: Farewell! Come back anytime.")
                break
            
            elif command == "BUY" and len(user_input) > 1:
                item_to_buy = user_input[1].title() # Capitalize first letter of each word (e.g., Health Potion)
                self.handle_trade(player, item_to_buy)
            
            else:
                print("[TRADER]: I didn't catch that. Try 'BUY [Item Name]' or 'LEAVE'.")

#chest class and interaction logic
class Chest:
    def __init__(self):
        self.is_looted = False # Default chest state, not looted
        self.chest_gold = random.randint(1, 15)
        self.chest_loot = {"Gold": self.chest_gold, "Battle Potion": 1}
        self.chest_difficulty = 60 # chance to open chest
        self.chest_damage = random.randint(1, 3)

    def attempt_open(self, player):
        if self.is_looted:
            print("\n[CHEST]: The chest has already been looted.")
            return True
        
        print(f"\n[CHEST]: A sturdy chest stands here. Attempting to open (Need > {100 - self.chest_difficulty}% chance)...")
        
        # roll random int between 1:100, if greater or equal to chest difficulty then pass
        if random.randint(1, 100) >= self.chest_difficulty:
            print("\n[CHEST]: SUCCESS! The lock breaks and the chest opens.")

            # iterate over chest loot table, add item to inventory, change chest state
            #TODO add logic for checking next inventory slot
            #TODO add logic for inventory full
            for item, quantity in self.chest_loot.items():
                player.char_inventory[item] = player.char_inventory.get(item, 0) + quantity
                print(f"\n[CHEST]: You found {quantity} x {item}!")
            self.is_looted = True
            return True
        else:
            #Upon failure
            # Adjust player health
            player.char_health -= self.chest_damage
            # Inform of failure
            print(f"\n[CHEST]: FAILURE! The lock slams shut, striking your hand. You take {self.chest_damage} damage! Current Health: {player.char_health}.")
            if player.char_health <= 0:
                 sys.exit("You died trying to open a chest.")
            print("\n[CHEST]: You can try again...")
            return False

#door class and interaction logic
class Door:
    # define object variables and default states
    def __init__(self,start_pos, end_pos):
        self.is_open = False # Default door state, closed
        self.has_trader = False # Default trader state, does not exist if door is closed
        self.start_pos = start_pos # Starting position
        self.end_pos = end_pos # Ending position

    # handle door check and movement
    def attempt_passage(self,player):
        # Approach Door
        print("\n[DOOR]: You encounter a heavy wooden door.")

        # Check door state
        if self.is_open:
            print("\n[DOOR]: The door is unlocked. You step through.")
            if self.has_trader:
                print("\n[DOOR]: A friendly trader is here! (Interaction offered)")
            return self.end_pos # Successful move
        
        if player.char_inventory.get("Key", 0) > 0:
            print("\n[DOOR]: You have a key! The door opens with a click.")
            # Change door state
            self.is_open = True
            # Use key and remove from inventory
            player.char_inventory.pop("Key")
            print("\n[DOOR]: Key used and door is now permanently open.")
            return self.end_pos # Successful move
        else:
            print("\n[DOOR]: The door is locked and you lack a key.")
            return self.start_pos # Failed move (stay in place)

# Create specific objects for the maps
trader_door = Door(start_pos=[0, 0], end_pos=[-1, 0])
trader_door.has_trader = True
treasure_chest = Chest()

npc_goblin = CombatNpc('Goblin', 25, 3)

# Game Map Logic
# Start = [0,0] or [X, Y]
# Going left decreases X by 1
# Going right increases X by 1
# Goign up increases y by 1
# Going down decreases y by 1

# --- 3. MAP DATA ---
MAP_DATA = {
    (0, 0): {
        "name" : "[START]",
        "interactions": {},
        "exits": {
            'WEST': (-1, 0),
            'NORTH': (0, 1),
            'EAST': (1, 0)
        }
    },
    (-1, 0): {
        "name" : "[Trader Map]",
        "interactions": {},
        "exits": {'EAST': (0, 0)}
    },
    (0, 1): {
        "name" : "[Chest Map]",
        "interactions": {},
        "exits": {
            'NORTH': (0, 2),
            'SOUTH': (0, 0)
        }
    },
    (0, 2): {
        "name" : "[Boss Map]",
        "interactions": {}, 
        "exits": {'SOUTH': (0, 1)}
    },
    (1, 0): {
        "name" : "[Chicken Map]",
        "interactions": {},
        "exits": {
            'WEST': (0, 0),
            'EAST': (2, 0)
        }
    },
    (2, 0): { 
        "name" : "[NPC Map]",
        "interactions": {}, 
        "exits": {'WEST': (1, 0)}
    }
}

#Function to check if potential pos exists
def is_valid_move(potential_pos):
    # Returns True if POS exists, False if doesn't
    return tuple(potential_pos) in MAP_DATA

#Function to calculate possible moves from current pos
def get_possible_moves(current_pos):
    return MAP_DATA.get(tuple(current_pos), {}).get("exits", {})

#Function with logic to navigate the player character
def navigate(player):
    # Define and store player position as a tuple
    current_pos_tuple = tuple(player.position)

    # Call the get_possible_moves function using player position as argument
    # This will help check where the player can move to
    options = get_possible_moves(player.position)
    location_data = MAP_DATA.get(current_pos_tuple)

    #Check for location specific commands
    location_specific_options = []

    #Check for Quest NPC map
    if current_pos_tuple == (2, 0):
        location_specific_options.append('TALK TO HANS')

    #Check for chest map
    if current_pos_tuple == (0, 1) and not treasure_chest.is_looted:
        location_specific_options.append('OPEN CHEST')

    #Check for Trade rmap
    if current_pos_tuple == (-1, 0):
        location_specific_options.append('TALK TO TRADER')

    #Check for Chicken Map
    if current_pos_tuple == (1, 0):
        location_specific_options.append('ATTACK CHICKEN')

    # Failsafe in case for some reason the map is a dead end
    if not options:
        print("\n--- Dead end. No options but to quit. ---")
        return
    
    # Display player options
    print("\n" + "="*50)
    print(f"You are at {location_data['name']} {player.position}.")
    print(player) # Calls the __str__ method

    all_options = list(options.keys()) + location_specific_options
    print("Possible commands:", ", ".join(all_options + ['STATUS', 'QUIT', 'JOURNAL', "USE POTION"]))

    # Handle input
    while True:
        choice = input("Enter direction (e.g., NORTH), 'STATUS' or 'QUIT': ").upper().strip()
        
        if choice == 'USE POTION':
            # Use potion and break if successful to show updated status
            if player.use_battle_potion():
                break
            continue

        if choice == 'QUIT':
            sys.exit("Game Ended.")
        
        if choice == 'STATUS':
            player_status(player)
            continue

        if choice == 'JOURNAL':
            print("\n[JOURNAL]: --- Quest Log ---")
            print(quest_journal(player)) 
            print("---------------------------")
            continue

        if choice in location_specific_options:
            if choice == 'OPEN CHEST':
                if treasure_chest.attempt_open(player):
                    print("\n[GAME]: Chest successfully handled. Options updated.")
                    break
            elif choice == 'TALK TO HANS':
                if player.quest_started == False and player.quest_finished == False:
                    global npc_hans_instance
                    npc_hans_instance.start_quest(player)
                    print(f"\n[GAME]: Quest started! Hans is satisfied.")
                    break
                elif player.quest_finished == False and player.quest_started == True and player.char_inventory.get("Magic Scroll", 0) > 0:
                    npc_hans_instance.complete_quest(player)
                    print(f"\n[GAME]: Quest complete! Hans is satisfied.")
                    break                    
            elif choice == 'TALK TO TRADER':
                global trader_instance
                trader_instance.interact(player)
            elif choice == 'ATTACK CHICKEN':
                new_chicken = CombatNpc("Chicken", 3 ,1)
                combat_result = combat(player, new_chicken)
                print(f"\n[COMBAT]: Result: {combat_result}. Returning to map options.")  
                break
                

        elif choice in options:
            destination_pos_tuple = options[choice]
            
            # --- INTERACTION HANDLING ---
            destination_data = MAP_DATA.get(destination_pos_tuple)
            interaction_function = destination_data.get("interactions", {}).get("arrival event")
            
            # If an interaction is defined for the arrival event:
            if interaction_function:
                # Door/Chest logic handles the result differently:
                
                if isinstance(interaction_function.__self__, Chest): 
                    # If the Chest interaction returns True, movement is successful
                    if interaction_function(player):
                        player.set_position(list(destination_pos_tuple))
                    # If False, the player stays put and the loop continues for re-try
                    break 

                elif isinstance(interaction_function.__self__, Door):
                    # Door returns the final position regardless of success/fail
                    final_pos = interaction_function(player)
                    player.set_position(final_pos)
                    break
                
                # Default/Other interaction
                else:
                    # Execute other interaction logic (e.g., Chicken fight)
                    interaction_function(player)
                    player.set_position(list(destination_pos_tuple))
                    break

            # If no interaction is defined, proceed with standard move
            else:
                player.set_position(list(destination_pos_tuple))
                break
                
        else:
            print("Invalid command or direction. Try again.")

# Checks for alphanumeric values
def name_validation(player_name):
    for char in player_name:
        if not char.isalnum():
            print(f'{char} is not allowed.')
            return False
    return True

# Function resposnible for rolling loot
def roll_variable_loot(drop_table):
    loot_gained = []
    for item, drop_denominator in drop_table.items():
        roll = random.randint(1, drop_denominator)
        if roll == 1:
            loot_gained.append(item)
    return loot_gained

# Function to print inventory and health
def player_status(player):
    print(f"\n--- {player.name}'s Status ---")
    print(f"Health: {player.char_health}")
    print("Inventory:")
    for item, quantity in player.char_inventory.items():
        print(f"    - {item}: {quantity}")

def combat(player, combatnpc):
    # Base Max Hit Calculation
    player_max_hit = int((player.char_level / player.char_magic_level) + (combatnpc.health / 10))
    
    # --- Battle Potion Logic: Apply temporary buff ---
    battle_potion_bonus = 0
    if player.battle_potion_active:
        battle_potion_bonus = 20
        player_max_hit += battle_potion_bonus
        print(f"[POTION]: Battle Potion Active! (+{battle_potion_bonus} bonus applied to max hit calculation.)")
    # --------------------------------------------------

    print(f"[COMBAT]: Starting fight with {combatnpc.name} (Max Hit: {combatnpc.max_hit}, HP: {combatnpc.health}).")
    print(f"[COMBAT]: {player.name}'s effective Max Hit: {player_max_hit}.")

    while player.char_health > 0 and combatnpc.health > 0:
        # Player turn
        player_combat_hit_roll = random.randint(0, player_max_hit)
        print(f"\n[COMBAT]: {player.name} hits {combatnpc.name} for {player_combat_hit_roll} damage.")
        combatnpc.health -= player_combat_hit_roll
        print(f"[COMBAT]: {combatnpc.name} has {max(0, combatnpc.health)} HP remaining.")

        # Check if NPC dead
        if combatnpc.health <= 0:
            print(f"\n[COMBAT]: {combatnpc.name} has been defeated!")
            
            # --- Battle Potion Logic: Decrement kill count on Victory ---
            if player.battle_potion_active:
                player.battle_potion_kills_left -= 1
                print(f"[POTION]: Battle Potion kill count reduced. {player.battle_potion_kills_left} kills remaining.")
                
                if player.battle_potion_kills_left <= 0:
                    player.battle_potion_active = False
                    print("[POTION]: The Battle Potion's effect fades. Your combat bonus is gone.")
            # --------------------------------------------------------------
            
            return "Victory" # <<< Guaranteed String Return

        # NPC turn
        npc_combat_hit_roll = random.randint(0, combatnpc.max_hit)
        print(f"[COMBAT]: {combatnpc.name} hits {player.name} for {npc_combat_hit_roll} damage.")
        player.char_health -= npc_combat_hit_roll
        print(f"[COMBAT]: {player.name} has {max(0, player.char_health)} HP remaining.")

        # Check if Player dead
        if player.char_health <= 0:
            print(f"\n[COMBAT]: {player.name} has died. Game Over!")
            sys.exit()

    # Fallback return in case the loop condition was false from the start (should not happen here)
    if player.char_health <= 0:
         return "Defeat (Pre-emptive Check)"
    elif combatnpc.health <= 0:
         return "Victory (Pre-emptive Check)"
    else:
         return "Combat ended unexpectedly" 

# Main function
def main():
    player_name = input('[GAME]: Please enter your username: ')
    if not name_validation(player_name):
        print("Character creation failed. Try again.")
        return
    
    # Create player object
    player = Player(player_name)
    print("[GAME]: Character profile loaded.")

    # Initialize global objects after player creation
    global npc_hans_instance, trader_instance, trader_door, treasure_chest, npc_goblin

    trader_door = Door(start_pos=[0, 0], end_pos=[-1, 0])
    trader_door.has_trader = True
    treasure_chest = Chest()
    npc_goblin = CombatNpc('Goblin', 25, 3)

    npc_hans_instance = Npc(player)
    trader_instance = Trader(player)

    while True:
        navigate(player)

if __name__ == "__main__":
    main()


    