import pygame
import random


#PYGAME INTIAL VARIABLES
pygame.init()
width, height = 860, 560
screen = pygame.display.set_mode((width, height)) #has to be a tuple
pygame.display.set_caption("Dungeon Crawler - FINAL")
clock = pygame.time.Clock()

title_font = pygame.font.SysFont("arial", 28, bold=True)
font = pygame.font.SysFont("arial", 22)
small_font = pygame.font.SysFont("arial", 16)
art_font = pygame.font.SysFont("courier", 11)

#COLORS
bg_dark = (24,24,32)
panel_grey = (42,42,56)
panel_light = (58, 58, 76)
white = (240, 240, 240)
muted = (180, 180, 195)
green = (70, 200, 110)
red = (215, 70, 70)
gold = (240, 195, 60)
blue = (80, 145, 235)
btn_color = (70, 70, 98)
btn_special = (95, 65, 125)
btn_danger = (145, 55, 55)

#PYGAME FUNCTIONS FOR HP, BUTTONS, AND ART
def draw_hp_bar(surface, x, y, w, h, current_hp, max_hp):
    pygame.draw.rect(surface, red, (x, y, w, h))
    if max_hp > 0 and current_hp > 0:
        fill_w = int(w * (max(0, current_hp) / max_hp))
        pygame.draw.rect(surface, green, (x, y, fill_w, h))
    pygame.draw.rect(surface, white, (x, y, w, h), 2)

def draw_button(surface, rect, text, bg_color=btn_color):
    pygame.draw.rect(surface, bg_color, rect, border_radius=6)
    pygame.draw.rect(surface, white, rect, 2, border_radius=6)
    label = small_font.render(text, True, white)
    surface.blit(label, label.get_rect(center=rect.center))

def draw_ascii_art(surface, art_str, x, y, color=green):
  if not art_str:
    return
  lines = art_str.strip("\n").splitlines()
  for idx, line in enumerate(lines):
    surf = art_font.render(line, True, color)
    surface.blit(surf, (x, y + idx * 12))



#PLAYER CLASSES
class Player: #BASE PLAYER STATS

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
        return "You raise your shield to parry. "
        

    def heal(self):
        #gives player a chance to heal themselves but leaves them open
        heal_amount = 30
        old_hp = self.hp
        self.hp = min(self.max_hp, self.hp + heal_amount)
        actual_healed = self.hp - old_hp
        return (
            f"You take a healing potion and recover {actual_healed} points of Health!" 
            f"your HP is now {self.hp}/{self.max_hp}. "
            )        

class Archer(Player): #archer class and stats with specific actions

    def __init__(self, name):
        super().__init__(name, hp=80, attack=30, defense=10)
        self.class_name = "Archer"
        self.dodge_chance = 0.30
        self.crit_chance = 0.30
        self.dodging = False

    def try_dodge(self):
        self.dodging = True
        return "You get ready to dodge the enemies attack. "

    def critical_strike(self, enemy):
        num = random.random()
        if self.crit_chance > num:
            crit_damage, rolls = roll_dice(2, 10, modifier=self.attack // 2)
            enemy.hp -= crit_damage
            return (f"You Steady your bow, fire . . . And get a CRITICAL HIT!! "
                    f"the {enemy.name} was dealt {crit_damage} points of damage! "
            )

        return "Your Attack misses and you are left open. "

class Wizard(Player): #wizard class and stats with specific actions

    def __init__(self, name):
        super().__init__(name, hp=60, attack=10, defense=10)
        self.class_name = "Wizard"
        self.mana = 100

    def cast_mana_blast(self, enemy):
        #consume mana to deal heavy damage to enemy
        if self.mana >= 10:
            self.mana -= 10
            magic_damage, _ = roll_dice(2, 8, modifier=self.attack)
            enemy.hp -= magic_damage
            return (f"You Channel arcane energy to deal a magic blast!"
                    f" the {enemy.name} was dealt {magic_damage} points of magic damage! "
                    f" You have {self.mana} Points of Mana left. "
            )
        
        return "You are out of Mana, the attack does nothing. "

    def refill_mana(self):
        #refills mana gauge but leaves you open
        self.mana = min(100, self.mana + 10)
        return (f"You channel arcane energy to refill your Mana."
                f" You now have {self.mana} Points of Mana. "
        )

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
            return "You Fly into a blinding RAGE! Your attack power surges!"
        return "You are already in a rage"

    def reset_rage(self):
        if self.raging:
            self.attack -= 20
            self.raging = False
            return "The rage subsides and you return to normal. "


#MONSTER CLASSES
class Monster: # BASE MONSTER CLASS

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

class Goblin(Monster): #GOBLIN MONSTER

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

class Dragon(Monster): #DRAGON / BOSS MONSTER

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

class Slime(Monster): #SLIME MONSTER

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

class Skeleton(Monster): #SKELETON MONSTER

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



#GAME FUNCTIONS AND LOGIC HELPERS
def roll_dice(num_dice, sides, modifier=0): #DICE FUNCTION FOR DETERMINING RANDOM DAMAGE MODIFIED WITH BOTH MONSTER AND PLAYER STATS
    rolls = [random.randint(1, sides) for _ in range(num_dice)]
    total = max(1, sum(rolls) + modifier)
    return total, rolls

def get_random_enemy(): #GETS A RANDOM ENEMY FOR COMBAT ENCOUNTER
    enemy_pool = [Goblin, Skeleton, Slime, Dragon]
    weights = [41, 32, 22, 5]
    chosen_enemy = random.choices(enemy_pool, weights=weights, k=1)[0]
    return chosen_enemy() # added () to instantiate the monster

def enemy_turn(player, enemy, temp_def_bonus=0): #FUNCTION FOR ENEMIES TURN LOGIC

    if not enemy.is_alive():
        return ""

    if isinstance(player, Warrior) and player.parrying:
        player.parrying = False
        if random.random() < player.parry_chance:
            counter_dmg = max(1, player.attack // 2)
            enemy.hp -= counter_dmg
            return (f"You successfully parry the enemies attack! "
                    f"You counter for {counter_dmg} damage!"
            )
        msg = "You missed your parry. "
    else:
        msg = ""

    if isinstance(player, Archer) and player.dodging:
        player.dodging = False
        if random.random() < player.dodge_chance:
            return "You successfully dodge the attack and take no damage. "
        return "Your dodge Missed. "

    raw_roll, rolls = roll_dice(1, 8, modifier=enemy.attack // 2)
    effective_def = player.defense + temp_def_bonus
    damage = max(3, raw_roll - (player.defense // 4))
    player.hp = max(0, player.hp - damage)
    return (f"{enemy.name} hits you for {damage} Damage!"
            f" (HP: {player.hp}/{player.max_hp})")

def finish_combat_if_ended(player, enemy): #FUNCTION TO END COMBAT
    if not enemy.is_alive():
        if isinstance(player, Barbarian):
            player.reset_rage()
        player.gold += enemy.gold_reward
        return (
            True,
            f"Victory! You defeated {enemy.name} and earned {enemy.gold_reward}"
            " gold!",
        )
    if not player.is_alive():
        if isinstance(player, Barbarian):
            player.reset_rage()
        return True, f"You fell to {enemy.name}..."
    return False, ""




#MAIN GAME LOOP
def main(): 
    global screen
    if not pygame.get_init():
        pygame.init()
    if pygame.display.get_surface() is None:
        screen = pygame.display.set_mode((width, height))

    #RUNS STATES FOR COMBAT, MARCHING, GAME OVER, VICTORY, AND CLASS SELECT
    # THATS THE REASON WHY ITS SO LARGE
 
    state = "CLASS_SELECT"
    goal_distance = 1000
    distance = 0
    march_timer = 0.0
    status_msg = "Choose your hero class to begin your dungeon run."
    sub_msg = ""
    action_msg = ""

    player = None
    enemy = None
    show_special_menu = False

    # Class select buttons
    class_buttons = [
        (pygame.Rect(80, 160, 330, 75), "Warrior", Warrior),
        (pygame.Rect(450, 160, 330, 75), "Archer", Archer),
        (pygame.Rect(80, 270, 330, 75), "Wizard", Wizard),
        (pygame.Rect(450, 270, 330, 75), "Barbarian", Barbarian),
    ]

    # Marching buttons
    step_btn = pygame.Rect(60, 475, 190, 50)
    auto_btn = pygame.Rect(270, 475, 190, 50)
    retreat_btn = pygame.Rect(480, 475, 170, 50)
    auto_marching = False

    # Combat buttons
    attack_btn = pygame.Rect(50, 475, 165, 50)
    defend_btn = pygame.Rect(230, 475, 165, 50)
    special_btn = pygame.Rect(410, 475, 185, 50)
    surrender_btn = pygame.Rect(610, 475, 180, 50)

    # Special sub-buttons
    spec1_btn = pygame.Rect(50, 415, 220, 45)
    spec2_btn = pygame.Rect(290, 415, 220, 45)
    back_btn = pygame.Rect(530, 415, 140, 45)

    # Restart button
    restart_btn = pygame.Rect(320, 455, 220, 55)

    def advance_march():
        nonlocal distance, state, enemy, status_msg, sub_msg, auto_marching
        step = random.randint(15, 30)
        distance = min(goal_distance, distance + step)
        sub_msg = ""

        if distance >= goal_distance:
            auto_marching = False
            state = "VICTORY"
            status_msg = f"You reached {goal_distance} ft and cleared the dungeon!"
            return

        if random.random() < 0.65:
            event_type = random.choices(
                ["enemy", "treasure", "trap"], weights=[55, 25, 20], k=1
            )[0]

            if event_type == "enemy":
                auto_marching = False
                enemy = get_random_enemy()
                show_special_menu = False
                state = "COMBAT"
                status_msg = f"AMBUSH!! {enemy.intro_text}"

            elif event_type == "treasure":
                found_gold = random.randint(15,45)
                player.gold += found_gold
                status_msg = f"You found {found_gold} gold!!! "


            else:
                trap_dmg = random.randint(5, 15)
                player.hp -= trap_dmg
                status_msg = f"OH NOOO! You fell into a trap and took {trap_dmg} Points of damage. "
                if not player.is_alive():
                    auto_marching = False
                    state = "GAME_OVER"

        else:
            status_msg = "You march through an eerily quiet corridor. "

    # ======================
    #        Game Loop
    # ======================
    running = True
    while running:
        dt = clock.tick(60) / 1000.0

        if not pygame.display.get_init():
            pygame.display.init()
            screen = pygame.display.set_mode((width, height))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos

                if state == "CLASS_SELECT":
                    for rect, label, cls in class_buttons:
                        if rect.collidepoint(pos):
                            player = cls("Hero")
                            distance = 0
                            auto_marching = False
                            state = "MARCHING"
                            status_msg = f"You enter the dungeon as a {player.class_name}! "
                            sub_msg = ""
                            break

                elif state == "MARCHING":
                    if step_btn.collidepoint(pos):
                        advance_march()
                    elif auto_btn.collidepoint(pos):
                        auto_marching = not auto_marching
                        march_timer = 0.0
                    elif retreat_btn.collidepoint(pos):
                        auto_marching = False
                        state = "GAME_OVER"
                        status_msg = "You turned back and left the dungeon."

                elif state == "COMBAT" and player and enemy:
                    if show_special_menu:
                        used_action = False
                        action_msg = ""

                        if isinstance(player, Warrior):
                            if spec1_btn.collidepoint(pos):
                                action_msg = player.parry()
                                used_action = True
                            elif spec2_btn.collidepoint(pos):
                                action_msg = player.heal()
                                used_action = True
                        elif isinstance(player, Archer):
                            if spec1_btn.collidepoint(pos):
                                action_msg = player.try_dodge()
                                used_action = True
                            elif spec2_btn.collidepoint(pos):
                                action_msg = player.critical_strike(enemy)
                                used_action = True
                        elif isinstance(player, Wizard):
                            if spec1_btn.collidepoint(pos):
                                action_msg = player.cast_mana_blast(enemy)
                                used_action = True
                            elif spec2_btn.collidepoint(pos):
                                action_msg = player.refill_mana()
                                used_action = True
                        elif isinstance(player, Barbarian):
                            if spec1_btn.collidepoint(pos):
                                action_msg = player.enter_rage()
                                used_action = True

                        if back_btn.collidepoint(pos):
                            show_special_menu = False

                        if used_action:
                            show_special_menu = False
                            ended, end_msg = finish_combat_if_ended(player, enemy)
                            if ended:
                                status_msg = action_msg
                                sub_msg = end_msg
                                enemy = None
                                state = ("MARCHING" if player.is_alive() else "GAME_OVER")
                            else:
                                enemy_msg = enemy_turn(player, enemy)
                                status_msg = action_msg
                                sub_msg = enemy_msg
                                if not player.is_alive():
                                    if isinstance(player, Barbarian):
                                        player.reset_rage()
                                    state = "GAME_OVER"

                    else:
                        if attack_btn.collidepoint(pos):
                            raw_roll, _ = roll_dice(1, 8, modifier=player.attack // 2)
                            dmg = max(2, raw_roll - (enemy.defense // 3))
                            enemy.hp = max(0, enemy.hp - dmg)
                            atk_msg = (
                                f"You hit {enemy.name} for {dmg} damage! ({enemy.hp}"
                                f" HP left)"
                                )

                            ended, end_msg = finish_combat_if_ended(player, enemy)
                            if ended:
                                status_msg = atk_msg
                                sub_msg = end_msg
                                enemy = None
                                state = "MARCHING" if player.is_alive() else "GAME_OVER"
                            else:
                                enemy_msg = enemy_turn(player, enemy)
                                status_msg = atk_msg
                                sub_msg = enemy_msg
                                if not player.is_alive():
                                    if isinstance(player, Barbarian):
                                        player.reset_rage()
                                    state = "GAME_OVER"


                        elif defend_btn.collidepoint(pos):
                            enemy_msg = enemy_turn(player, enemy, temp_def_bonus=10)
                            status_msg = "You brace yourself (+10 Defense for this turn)."
                            sub_msg = enemy_msg
                            if not player.is_alive():
                                if isinstance(player, Barbarian):
                                    player.reset_rage()
                                state = "GAME_OVER"

                        elif special_btn.collidepoint(pos):
                            show_special_menu = True

                        elif surrender_btn.collidepoint(pos):
                            if isinstance(player, Barbarian):
                                player.reset_rage()
                            player.hp = 0
                            enemy = None
                            state = "GAME_OVER"
                            status_msg = "You surrendered and your run ended."
                            sub_msg = ""

            elif state in ("GAME_OVER", "VICTORY"):
                if restart_btn.collidepoint(pos):
                    player = None
                    enemy = None
                    distance = 0
                    auto_marching = False
                    show_special_menu = False
                    state = "CLASS_SELECT"
                    status_msg = "Choose your hero class to begin a new run."
                    sub_msg = ""

        # Auto-march timer
        if state == "MARCHING" and auto_marching:
            march_timer += dt
            if march_timer >= 0.65:
                march_timer = 0.0
                advance_march() 


        # ===================================
        #             RENDER
        # ===================================     
        screen.fill(bg_dark)

        if state == "CLASS_SELECT":
            header = title_font.render(
                "DUNGEON CRAWLER — CHOOSE YOUR CLASS", True, gold
            )
            screen.blit(header, header.get_rect(center=(width // 2, 70)))
            sub = small_font.render(
                "Click a class card to start your march through the dungeon", True, muted)
            screen.blit(sub, sub.get_rect(center=(width // 2, 110)))

            descriptions = {
                "Warrior": "HP: 100 | ATK: 20 | DEF: 20  —  Parry & Heal",
                "Archer": "HP: 80  | ATK: 30 | DEF: 10  —  Dodge & Crit",
                "Wizard": "HP: 60  | ATK: 10 | DEF: 10  —  Mana Blast & Refill",
                "Barbarian": "HP: 140 | ATK: 30 | DEF: 0   —  Rage (+20 ATK)",
                }

            for rect, label, _ in class_buttons:
                draw_button(screen, rect, "", bg_color=panel_grey)
                name_s = font.render(label, True, gold)
                desc_s = small_font.render(descriptions[label], True, white)
                screen.blit(name_s, (rect.x + 16, rect.y + 12))
                screen.blit(desc_s, (rect.x + 16, rect.y + 44))

        else:
            # Top HUD bar
            pygame.draw.rect(screen, panel_grey, (20, 15, width - 40, 52),
                    border_radius=8)
            if player is not None:
                mana_str = (
                    f"  |  Mana: {player.mana}" if isinstance(player, Wizard) else "")
                hud_str = (
                    f"{player.name} ({player.class_name})  |  Gold: {player.gold}"
                    f"{mana_str}  |  Distance: {distance}/{goal_distance} ft")
                
            else:
                hud_str = "No hero Selected. "
            screen.blit(font.render(hud_str, True, gold), (35, 30))

                # Distance progress bar
            prog_x, prog_y, prog_w, prog_h = 40, 82, width - 80, 16
            pygame.draw.rect(
            screen, panel_light, (prog_x, prog_y, prog_w, prog_h), border_radius=4
            )
            fill_w = int(prog_w * min(1.0, distance / goal_distance))
            pygame.draw.rect(
            screen, blue, (prog_x, prog_y, fill_w, prog_h), border_radius=4
            )
            pygame.draw.rect(
            screen, white, (prog_x, prog_y, prog_w, prog_h), 2, border_radius=4
            )

            # Player panel
            pygame.draw.rect(
            screen, panel_grey, (40, 115, 250, 215), border_radius=8
            )
            if player is not None:
                screen.blit(font.render(player.class_name, True, white), (56, 128))
                screen.blit(small_font.render(f"ATK: {player.attack}   DEF: {player.defense}", True, muted), (56, 158))
                draw_hp_bar(screen, 56, 275, 218, 22, player.hp, player.max_hp)
                screen.blit(small_font.render(f"HP: {player.hp}/{player.max_hp}", True, white), (62, 277))
                
            else:
                screen.blit(font.render("No hero", True, white), (62, 277))

            # Enemy panel (during combat)
            if state == "COMBAT" and enemy:
                pygame.draw.rect(screen, panel_grey, (320, 115, 500, 215), border_radius=8)
                screen.blit(font.render(enemy.name, True, red), (336, 128))
                screen.blit(small_font.render(f"ATK: {enemy.attack}   DEF: {enemy.defense}   Reward:"
                    f" {enemy.gold_reward}g", True, muted), (336, 158))
                draw_ascii_art(screen, enemy.ascii_art, 565, 122, color=green)
                draw_hp_bar(screen, 336, 275, 210, 22, enemy.hp, enemy.max_hp)
                screen.blit(small_font.render(f"HP: {enemy.hp}/{enemy.max_hp}", True, white), (342, 277))

            # Status & sub-message box
            pygame.draw.rect(screen, panel_grey, (40, 345, width - 80, 60), border_radius=8)
            screen.blit(small_font.render(status_msg, True, white), (55, 355))
            if sub_msg:
                screen.blit(small_font.render(sub_msg, True, gold), (55, 378))

            # Action buttons per state
            if state == "MARCHING":
                draw_button(screen, step_btn, "March Step")
                draw_button(screen, auto_btn, "Stop Auto" if auto_marching else "Auto March", bg_color=btn_special if auto_marching else btn_color)
                draw_button(screen, retreat_btn, "Retreat", bg_color=btn_danger)

            elif state == "COMBAT":
                if show_special_menu:
                    if isinstance(player, Warrior):
                        draw_button(screen, spec1_btn, "Parry (30%)", btn_special)
                        draw_button(screen, spec2_btn, "Heal (+30 HP)", btn_special)
                    elif isinstance(player, Archer):
                        draw_button(screen, spec1_btn, "Dodge (30%)", btn_special)
                        draw_button(screen, spec2_btn, "Critical Strike", btn_special)
                    elif isinstance(player, Wizard):
                        draw_button(screen, spec1_btn, "Mana Blast (10 MP)", btn_special)
                        draw_button(screen, spec2_btn, "Refill Mana (+25)", btn_special)
                    elif isinstance(player, Barbarian):
                        draw_button(screen, spec1_btn, "Rage (+20 ATK)", btn_special)
                        draw_button(screen, back_btn, "Back", btn_color)
                else:
                    draw_button(screen, attack_btn, "Attack")
                    draw_button(screen, defend_btn, "Defend (+10 DEF)")
                    draw_button(screen, special_btn, "Special", btn_special)
                    draw_button(screen, surrender_btn, "Surrender", btn_danger)

            elif state in ("GAME_OVER", "VICTORY"):
                banner_color = gold if state == "VICTORY" else red
                banner_txt = (f"VICTORY! Final Gold: {player.gold}"
                    if state == "VICTORY"
                    else f"GAME OVER! Reached {distance} ft | Gold: {player.gold}")
                b_surf = font.render(banner_txt, True, banner_color)
                screen.blit(b_surf, (50, 422))
                draw_button(screen, restart_btn, "Play Again", bg_color=btn_special)

        pygame.display.flip()


if __name__ == "__main__":
    main()


