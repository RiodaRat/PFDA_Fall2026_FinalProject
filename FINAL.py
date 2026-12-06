import pygame
import random
import time


#this is where I will be prototyping my code up until the final version

#pygame stuff
pygame.init()
width, height = 800, 500
screen = pygame.display.set_mode(width, height)
pygame.display.set_caption("Dungeon Crawler - FINAL")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 22)
small_font = pygame.font.SysFont("arial", 16)

#colors
bg_dark = (24,24,32)
panel_grey = (42,42,56)
white = (240,240,240)
green = (70,200,110)
red = (215,70,70)
gold = (240,195,60)

#pygame functions
def draw_hp_bar(surface, x, y, width, height, current_hp, max_hp):
    pygame.draw.rect(surface, red, (x, y, width, height))
    if max_hp > 0 and current_hp > 0:
        fill_w = int(width * (max(0, current_hp) / max_hp))
        pygame.draw.rect(surface, green, (x, y, fill_w, height))
    pygame.draw.rect(surface, white, (x, y, width, height), 2)

def draw_button(surface, rect, text, bg_color=(70, 70, 95)):
    pygame.draw.rect(surface, bg_color, rect, border_radius=6)
    pygame.draw.rect(surface, white, rect, 2, border_radius=6)
    label = small_font.render(text, True, white)
    surface.blit(label, label.get_rect(center=rect.center))

def spawn_enemy():
    return random.choice([Goblin, Skeleton, Slime, Dragon])()





#player classes
class Player: #player class and stats

    def __init__(self, name, hp, attack, defense):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.defense = defense
        self.gold = 0


    def is_alive(self):
        return self.hp > 0

class Warrior(Player): #warrior class and stats and specific actions

    def __init__(self, name):
        super().__init__(name, hp=100, attack=20, defense=20)
        self.class_name = "Warrior"
        self.parry_chance = 0.30
        self.parrying = False

    def parry(self):
        #potential to parry enemy attack and recieve no damage
        self.parrying = True
        print("You raise your shield to parry. ")
        

    def heal(self):
        #gives player a chance to heal themselves but leaves them open
        heal_amount = 30
        old_hp = self.hp

        self.hp = min(self.max_hp, self.hp + heal_amount)

        actual_healed = self.hp - old_hp

        print(f"You take a healing potion and recover {actual_healed} points of Health! your HP is now {self.hp}/{self.max_hp}. ")        

class Archer(Player): #archer class and stats with specific actions

    def __init__(self, name):
        super().__init__(name, hp=80, attack=30, defense=10)
        self.class_name = "Archer"
        self.dodge_chance = 0.30
        self.crit_chance = 0.30
        self.dodging = False

    def try_dodge(self):
        self.dodging = True
        print("You get ready to dodge the enemies attack. ")

    def critical_strike(self, enemy):
        num = random.random()
        if self.crit_chance > num:
            crit_damage, rolls = roll_dice(2, 10, modifier=self.attack // 2)
            enemy.hp -= crit_damage
            print(f"You Steady your bow, fire . . . And get a CRITICAL HIT!! the {enemy.name} was dealt {crit_damage} points of damage! ")

        else:
            print("Your Attack misses and you are left open. ")

class Wizard(Player): #wizard class and stats with specific actions

    def __init__(self, name):
        super().__init__(name, hp=60, attack=10, defense=10)
        self.class_name = "Wizard"
        self.mana = 100

    def cast_mana_blast(self, enemy):
        #consume mana to deal heavy damage to enemy
        if self.mana >= 10:
            self.mana -= 10
            magic_damage, rolls = roll_dice(2, 8, modifier=self.attack)
            enemy.hp -= magic_damage
            print(f"You Channel arcane energy to deal a magic blast! the {enemy.name} was dealt {magic_damage} points of magic damage! You have {self.mana} Points of Mana left. ")
            return True
        else:
            print("You are out of Mana, the attack does nothing. ")
            return False

    def refill_mana(self):
        #refills mana gauge but leaves you open
        self.mana = min(100, self.mana + 10)
        print(f"You channel arcane energy to refill your Mana. You now have {self.mana} Points of Mana. ")

class Barbarian(Player): #barbarian class and stats with specific actions

    def __init__(self, name):
        super().__init__(name, hp=140, attack=30, defense=0)
        self.class_name = "Barbarian"
        self.raging = False

    def enter_rage(self):
        #boost attack power temporarily
        if not self.raging:
            self.raging = True
            self.attack += 20
            print(f"You Fly into a blinding RAGE! Your attack power surges!")
        else:
            print("You are already in a rage")

    def reset_rage(self):
        if self.raging:
            self.attack -= 20
            self.raging = False
            print("The rage subsides and you return to normal. ")




#monster classes
class Monster:

    def __init__(self, name, hp, attack, defense, gold_reward, intro_text, ascii_art=""):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.defense = defense
        self.gold_reward = gold_reward
        self.intro_text = intro_text
        self.ascii_art = ascii_art

    def is_alive(self):
        return self.hp > 0

class Goblin(Monster): #monster class and stats

    def __init__(self):
        art = r"""
         ,      ,
        /(.-""-.)\
    |\  \/      \/  /|
    | \ / =.  .= \ / |
    \( \   o\/o   / )/
     \_, '-/  \-' ,_/
       /   \__/   \
       \ \__/\__/ /
     ___\ \|--|/ /___
   /`    \      /    `\
        """
        super().__init__(name="Goblin", hp=20, attack=12, defense=5, gold_reward=10, 
        intro_text="A scrappy Goblin blocks your path! ", ascii_art=art
        )

class Dragon(Monster):

    def __init__(self):
        art = r"""
      \****__              ____                                              
         |    *****\_      --/ *\-__                                          
         /_          (_    ./ ,/----'                                         
Art by     \__         (_./  /                                                
 Ironwing     \__           \___----^__                                       
               _/   _                  \                                      
        |    _/  __/ )\"\ _____         *\                                    
        |\__/   /    ^ ^       \____      )                                   
         \___--"                    \_____ )                                  
                                          "
"""
        super().__init__(name="Dragon", hp=200, attack=200, defense=200, 
        gold_reward=200, 
        intro_text="A Terrifiying Dragon Looms over you. ", ascii_art=art
        )

class Slime(Monster):

    def __init__(self):
        art = r"""
          .-------.
        .'  o   o  `.
       /   .-----.   \
      |  .'       `.  |
      `-'-----------'-'
        """
        super().__init__(name="Slime", hp=20, attack=5, defense=30,
        gold_reward=20,
        intro_text="A Gooey Slime blocks your path. ",
        ascii_art=art
        )

class Skeleton(Monster):

    def __init__(self):
        art = r"""      
          .-.
         (o.o)
          |=|
         __|__
       //.=|=.\\
      // .=|=. \\
      \\ .=|=. //
       \\(_=_)//
        (:| |:)
         || ||
         () ()
         || ||
         || ||
    l42 ==' '=="""
        super().__init__(name="Skeleton", hp=20, attack=20, defense=0,
        gold_reward=30,
        intro_text="A Skeleton blocks your path. ",
        ascii_art=art
        )




#game functions
def roll_dice(num_dice, sides, modifier=0):
    rolls = [random.randint(1, sides) for _ in range(num_dice)]
    total = max(1, sum(rolls) + modifier)
    return total, rolls

def invalid(): #function for when an option is invalid
    print("INVALID OPTION!! ")
    return

def choose_class(hero_name): #choosing heros class

    print("\nChoose Your Hero's Class:")
    print("1. Warrior / 2. Archer / 3. Wizard / 4. Barbarian")
    
    while True:
        choice = input("Enter choice (1-4): ")
        if choice == '1':
            return Warrior(hero_name)
        elif choice == '2':
            return Archer(hero_name)
        elif choice == '3':
            return Wizard(hero_name)
        elif choice == '4':
            return Barbarian(hero_name)
        else:
            invalid()

def get_random_enemy():
    enemy_pool = [Goblin, Skeleton, Slime, Dragon]
    weights = [41, 32, 22, 5]
    chosen_enemy = random.choices(enemy_pool, weights=weights, k=1)[0]
    return chosen_enemy() # added () to instantiate the monster

def enemy_turn(player, enemy):


    if not enemy.is_alive():
        return

    if isinstance(player, Warrior) and player.parrying:
        player.parrying = False
        if random.random() < player.parry_chance:
            counter_dmg = max(1, player.attack // 2)
            enemy.hp -= counter_dmg
            print("You successfully parry the enemies attack! ")
            return
        print("You missed your parry. ")

    if isinstance(player, Archer) and player.dodging:
        player.dodging = False
        if random.random() < player.dodge_chance:
            print("You successfully dodge the attack and take no damage. ")
            return
        print("Your dodge Missed. ")

    raw_roll, rolls = roll_dice(1, 8, modifier=enemy.attack // 2)
    damage = max(3, raw_roll - (player.defense // 4))
    player.hp = max(0, player.hp - damage)
    print(f"{enemy.name} hits you for {damage} Damage! (HP: {player.hp}/{player.max_hp})")

def pause(seconds=0.7):
    time.sleep(seconds)



#main game loop
def run_combat(player, enemy): #combat loop
    if enemy.ascii_art:
        print(enemy.ascii_art)
    print(f"{enemy.intro_text}")
    pause(2)

    #changing my combat loop out of the play game function and into its own seperate function

    while enemy.is_alive() and player.is_alive():
        print()
        print("----------------------------------------------------------------------------")
        print(f"   COMBAT!! {player.name} (HP: {player.hp}/{player.max_hp}) VS {enemy.name} (HP: {enemy.hp}/{enemy.max_hp})   ")
        print("----------------------------------------------------------------------------")
        print("\n ACTIONS: [1] to ATTACK, [2] to DEFEND, [3] to SPECIAL, [4] to SURRENDER ")
        action = input("CHOOSE YOUR ACTION!! ")

        if action == '1':
            raw_roll, rolls = roll_dice(1, 8, modifier=player.attack // 2)
            damage = max(2, raw_roll - (enemy.defense // 3))
            enemy.hp -= damage
            print(f"\nYou strike the {enemy.name} for {damage} Points of Physical Damage! The {enemy.name} has {enemy.hp}/{enemy.max_hp} HP left. ")
            pause(0.7)
            if enemy.is_alive():
                enemy_turn(player, enemy)
                pause(0.7)

        elif action == '2':
            player.defense += 10
            print(f"\nYou brace for the enemies attack. ")
            pause(0.6)
            enemy_turn(player, enemy)
            pause(0.8)
            player.defense -= 10

        elif action == '3':
            if player.class_name == "Warrior":
                print("\n Your SPECIAL actions include. [1] to PARRY and [2] to HEAL. ")
                war_action = input("CHOOSE YOUR ACTION!! or press [3] to back out. ")
                if war_action == '1':
                    player.parry()
                    pause(0.8)
                    enemy_turn(player, enemy)
                elif war_action == '2':
                    player.heal()
                    pause(0.8)
                    enemy_turn(player, enemy)
                elif war_action == '3':
                    continue
                else:
                    invalid()

            elif player.class_name == "Archer":
                print("\n Your SPECIAL actions include. [1] to DODGE and [2] to CRITICAL STRIKE. ")
                arch_action = input("CHOOSE YOUR ACTION!! or press [3] to back out. ")
                if arch_action == '1':
                    player.try_dodge()
                    pause(0.8)
                    enemy_turn(player, enemy)
                elif arch_action == '2':
                    player.critical_strike(enemy)
                    pause(0.8)
                    enemy_turn(player, enemy)
                elif arch_action == '3':
                    continue
                else:
                    invalid()

            elif player.class_name == "Wizard":
                print("\n Your SPECIAL actions include. [1] to MANA BLAST and [2] to REFILL. ")
                wiz_action = input("CHOOSE YOUR ACTION!! or press [3] to back out. ")
                if wiz_action == '1':
                    player.cast_mana_blast(enemy)
                    pause(0.8)
                    enemy_turn(player, enemy)
                elif wiz_action == '2':
                    player.refill_mana()
                    pause(0.8)
                    enemy_turn(player, enemy)
                elif wiz_action == '3':
                    continue
                else:
                    invalid()

            elif player.class_name == "Barbarian":
                print("\n Your SPECIAL actions include. [1] to RAGE. ")
                bar_action = input("CHOOSE YOUR ACTION!! or press [3] to back out. ")
                if bar_action == '1':
                    player.enter_rage()
                    pause(0.8)
                    enemy_turn(player, enemy)
                elif bar_action == '3':
                    continue
                else:
                    invalid()

        elif action == '4':
            sur_action = input("Are you sure you want to surrender??? [Y] for yes and [N] for no. ").lower()
            if sur_action == 'y':
                print(f"\nYou Surrender to {enemy.name} and become a slave to the dungeon and your run ends. ")
                player.hp = 0
                return False
            elif sur_action == 'n':
                print("You Clutch Your weapon tight and continue the fight! ")
                continue
            else:
                invalid()
        else:
            invalid()
        
    if isinstance(player, Barbarian):
        player.reset_rage()

    if player.is_alive() and not enemy.is_alive():
        player.gold += enemy.gold_reward
        print(f"\nVictory! You defeated {enemy.name} and got {enemy.gold_reward} Gold! ")
        return True

    return False

def trigger_random_event(player): #function to generate random events 
    event_type = random.choices(["enemy", "treasure", "trap"],
    weights=[50, 25, 20], k=1
    )[0]

    if event_type == "enemy":
        enemy = get_random_enemy()
        print(f"AMBUSH!! {enemy.intro_text}")
        run_combat(player, enemy)

    elif event_type == "treasure":
        found_gold = random.randint(15,45)
        player.gold += found_gold
        print(f"\nYou found {found_gold} gold!!! ")
        print()

    elif event_type == "trap":
        trap_dmg = random.randint(5, 15)
        player.hp -= trap_dmg
        print(f"\nOH NOOO! You fell into a trap and took {trap_dmg} Points of damage. ")

def march_through_dungeon(player, goal_distance):
    distance = 0
    march_lines = [
        "You press on deeper into the dungeon you go . . . ",
        "Your torch flickers as you keep moving forward . . . ",
        "Footsteps echo ahead as you march on . . . ",
    ]

    print(f"\nWelcome, {player.name} the {player.class_name}! Your Journey begins as you step past the dungeon gates . . . ")

    while player.is_alive() and distance < goal_distance:
        step = random.randint(15, 30)
        distance = min(goal_distance, distance + step)
        print(random.choice(march_lines))
        time.sleep(0.7)

        if random.random() < 0.65:
            trigger_random_event(player)

        else:
            print("You march on . . . ")

        if not player.is_alive():
            break

        if distance < goal_distance:
            choice = input("Press [ENTER] to keep marching or [Q] to leave. ").lower()
            if choice == "q":
                print("You turn back and leave the dungeon. ")
                break
    
    if player.is_alive() and distance >= goal_distance:
        print(f"\nCONGRATS! You reached the end of the dungeon with {player.gold} Gold! ")







#main game function
def play_game(): #main game loop
    print("=================================")
    print("  DUNGEON CRAWLER: FINAL  ")
    print("=================================")

    hero_name = input("What is your hero's name?: ")
    player = choose_class(hero_name)
    march_through_dungeon(player, goal_distance=1000)

    #end game check
    if not player.is_alive():
        print("\nGAME OVER! You died in the dungeon . . . ")

    else:
        print(f"\nRUN COMPLETE: Final Gold: {player.gold}")

if __name__ == "__main__":
    play_game()


