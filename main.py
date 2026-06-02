#IMPORTS
import random
from functools import partial

#MODELS WITH INHERITANCE
class Card: #Parent Class
    def __init__(self, name, category):
        self.name = name #string
        self.category = category #string
        self.subcategory = None #string
        self.ability = None #function
        self.player = None #object
    def __str__(self):
        if self.ability is None:
            ability_name = "No Ability"
        elif hasattr(self.ability, '__name__'):
            ability_name = self.ability.__name__        # regular function or lambda
        else:
            ability_name = self.ability.func.__name__   # functools.partial
        return f"{self.category} {self.subcategory} | {self.name} - {ability_name}\n"
    def set_subcategory(self, subcategory):
        self.subcategory = subcategory
    def set_ability(self, ability):
        self.ability = ability
    def set_player(self, player):
        self.player = player
    def use_ability(self):
        self.ability

class Party_Leader(Card):
    def __init__(self, name, category, ability):
        super().__init__(name, "Party Leader")
        self.set_subcategory(category)
        self.set_ability(ability)

class Hero(Card):
    def __init__(self, name, category, ability):
        super().__init__(name, "Hero")
        self.set_subcategory(category)
        self.set_ability(ability)

class Monster(Card):
    def __init__(self, name, hero_num_req, penalty_num, victory_num, penalty_func, ability):
        super().__init__(name, "Monster")
        self.hero_num_req = hero_num_req
        self.penalty_num = penalty_num
        self.victory_num = victory_num
        self.penalty_func = penalty_func
        self.set_ability(ability)
    def __str__(self):
        if self.ability is None:
            ability_name = "No Ability"
        elif hasattr(self.ability, '__name__'):
            ability_name = self.ability.__name__        # regular function or lambda
        else:
            ability_name = self.ability.func.__name__   # functools.partial
        return f"{self.category} | {self.name} - {ability_name}\nNumber of Heroes Required: {self.hero_num_req}\nRoll {self.penalty_num}- | Sacrifice a Hero\nRoll {self.victory_num}+ | Slay the Monster\n"
    def call_penalty():
        self.penalty_func

class Modifier(Card):
    def __init__(self, add, subtract):
        super().__init__(None, "Modifier")
        self.add = add
        self.subtract = subtract
    def __str__(self):
        return f"{self.category} | +{self.add} / -{self.subtract}"

class Challenge(Card):
    def __init__(self):
        super().__init__(None, "Challenge")
    def declare_challenge():
        print("You've been challenged!")
        
class Magic(Card):
    def __init__(self, name, ability):
        super().__init__(name, "Magic")
        self.set_ability(ability)
    def use_ability():
        self.ability

class Item(Card): 
    def __init__(self, name, ability):
        super().__init__(name, "Item")
        self.set_ability(ability)

class Cursed_Item(Card):
    def __init__(self, name, ability):
        super().__init__(name, "Cursed Item")
        self.set_ability(ability)



class Player():
    def __init__(self, name):
        self.name = name
        self.hand = [] # list of cards
        self.monsters_slain = [] # monster cards
        self.heroes_collected = [] # abstracts hero cards from inventory
        self.action_points = 3
    def add_to_hand(self, item_index):
        self.hand.append(item_index)
    def remove_from_hand(self, item_index):
        self.hand.pop(item_index)
    def print_inventory(self):
        count = 0
        for i in self.hand:
            print(count)
            print(i)



class Ability():
    def __init__(self, name, function):
        self.name = name #stores string
        self.function = function #stores function



#GLOBAL VARIABLES
dice_amount = 2
attack_monster = True

# Name | Category | SubCategory | Ability |
# [
#     ['The Divine Arrow', 'Party Leader', 'Ranger', increment_roll(dice_amount, 1, attack_monster)]
# ]



#METHODS
#basic gameplay function
def generate_card():
    #creates a card object and return it
    # The_Divine_Arrow = Party_Leader("The Divine Arrow", "Ranger", increment_roll(dice_amount, 1, attack_monster))
    print("Card was generated and returned")
    
def generate_hand():
    #creates a hand of 5 cards and pushes it into players inventory
    print("You were given 5 cards")
    
def sacrifice_hero():
    print("Your Hero was Sacrificed")

def menu():
    print("01 - Quit Game \n02 - Finish Turn \n")
    
    print("Following Actions Cost 1 Action Pt")
    print("03 - Draw Card \n04 - Play Card \n05 - Use Hero Ability")
    
    print("Following Actions Cost 2 Action Pt")
    print("06 - Attack Monster")
    
    print("Following Actions Cost 3 Action Pt")
    print("07 - Draw New Hand/5 Cards")

def roll_one_die():
    output = random.randint(1,6)
    return output

def roll_two_die():
    output = random.randint(1,12)
    return output
    

    
#abilities functions
def increment_roll(dice_amt, given, condition):
    # print("increment_roll was ran")
    if condition:
        dice_amt = dice_amt + given
        return dice_amt
    return dice_amt
def draw_card(player, condition):
    if condition:
        player.generate_card()


#Ability Objects
incr_ability = Ability("increment_roll", increment_roll(dice_amount, 1))

#(self, name, category, ability)
# incr_ability = partial(increment_roll, dice_amount, 1, attack_monster)
The_Divine_Arrow = Party_Leader("The Divine Arrow", "Ranger", incr_ability)

#(self, name, hero_num_req, penalty_num, victory_num, penalty_func, ability)
sacrif_ability = partial(sacrifice_hero)
gen_ability = partial(generate_card)
Arctic_Aries = Monster("Arctic Aries", 1, 6, 10, sacrif_ability, gen_ability )

#
Buttons = Hero("Buttons", "Wizard", gen_ability)

# Modifier
Modifier_Card = Modifier(2, 4)

# Magic
# dis_ability = partial
# Entangling_Trap = Magic("Entangling Trap", "Magic", )

print(The_Divine_Arrow)
print(Arctic_Aries)
print(Buttons)
print(Modifier_Card)











