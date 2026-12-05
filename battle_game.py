import random
import time

# initial stats
player_health = 100
enemy_health = 100
player_atk = random.randint(1, 30)
player_def = random.randint(1, 20)
# The enemy's stats are rolled ONCE so the fight is not pure luck every round
enemy_base_atk = random.randint(10, 30)
enemy_atk = enemy_base_atk
enemy_def = random.randint(1, 20)


def mage_profile():
    global player_atk
    global player_def
    mage_abilities = {
        'lightning': random.randint(5, 40),       # risky: huge range
        'lava splash': random.randint(15, 30),    # steady damage
        'special wind': random.randint(12, 24),   # lower damage, better defence
    }
    print("You have chosen to be a mage, here is a list of your abilities:", list(mage_abilities.keys()))
    while True:
        choose = str(input("Choose your ability to use in this fight: ")).strip().lower()
        if choose in mage_abilities.keys():
            break
        else:
            print("That is not one of your abilities, try again.")
            continue
    value = mage_abilities[choose]
    print("You chose this ability", choose, "with this power", value)
    player_atk = value
    if choose == 'special wind':
        player_def = random.randint(10, 25)
    else:
        player_def = random.randint(1, 15)


def knight_profile():
    print("You have chosen to become an honorary knight. Serve the crown and your kingdom well.")
    knight_abilities = {
        "defence": ("Heavy Shield", random.randint(15, 35)),
        "attack": ("Lethal Thrust", random.randint(10, 35)),
        "all rounder": ("Sword and Shield", random.randint(5, 30)),
    }
    sword_or_shield = [s for s in knight_abilities.keys()]
    print("Choose wisely from the categories below your desired ability, valiant hero!", sword_or_shield)
    while True:
        pick = input("Pick now and defend your honor and your kingdom: ").strip().lower()
        if pick in knight_abilities.keys():
            break
        else:
            print("That is not a category, try again.")
            continue
    global player_atk
    global player_def
    print("You have chosen this ability", knight_abilities[pick][0])
    if pick == sword_or_shield[0]:
        player_def = knight_abilities[pick][1]
        player_atk = random.randint(5, 25)
    elif pick == sword_or_shield[1]:
        player_def = random.randint(1, 20)
        player_atk = knight_abilities[pick][1]
    elif pick == sword_or_shield[2]:
        player_def = knight_abilities[pick][1]
        player_atk = knight_abilities[pick][1]


def assasin_profile():
    print("You have chosen to be a deadly assassin \n Go!!! Onwards silent stalker and take out your enemies.")
    assasin_abilities = {
        'toss of fate': random.randint(1, 30),
        'fatal strike': random.randint(1, 40),
        'poison blade': random.randint(5, 30),
    }
    while True:
        select = input(f"Select well, your desired ability for this mission {list(assasin_abilities.keys())}: ").strip().lower()
        if select in assasin_abilities.keys():
            break
        else:
            print("That is not an ability, try again.")
            continue
    global player_atk
    global player_def
    global enemy_atk
    if select == 'toss of fate':
        print(f"You have chosen to use this ability toss of fate with power {assasin_abilities['toss of fate']}")
        if assasin_abilities['toss of fate'] >= 10 and assasin_abilities['toss of fate'] < 25:
            player_atk = random.randint(1, 30)
            player_def = random.randint(1, 20)
            # max(0, ...) stops the enemy attack going negative (which would heal you)
            enemy_atk = max(0, enemy_atk - player_atk)
        elif assasin_abilities['toss of fate'] >= 25:
            print("You completely dodged this attack, well done you are totally on fire.")
            player_atk = random.randint(1, 20)
            player_def = random.randint(1, 20)
            enemy_atk = 0
        else:
            player_atk = random.randint(1, 20)
            player_def = random.randint(1, 10)
    elif select == 'fatal strike':
        print(f"You have chosen to use this ability fatal strike with power {assasin_abilities['fatal strike']}")
        player_atk = assasin_abilities['fatal strike']
        player_def = random.randint(1, 15)
    elif select == 'poison blade':
        print(f"You have chosen to use this ability poison blade with power {assasin_abilities['poison blade']}")
        if assasin_abilities['poison blade'] > 20:
            print("Poison has started to take effect, Poison damage + 10")
            player_atk = assasin_abilities['poison blade']
            player_atk = player_atk + 10
            player_def = random.randint(1, 10)
        else:
            player_atk = assasin_abilities['poison blade']
            player_def = random.randint(1, 15)


print("⚔️ The Battle Begins! ⚔️\n")
print("Welcome to Barrie's Game Young Adventurer!\n")
print("Choose your destiny now!\n ")
print("Choose to be a: 1.Sorcerer/Mage 2.Knight of Honour 3.A Deadly Assassin")
while True:
    try:
        career = int(input("Input career path now, choose either option 1, 2 or 3: "))
        if career <= 0 or career > 3:
            print("Choose a career between 1 to 3")
        else:
            break
    except ValueError as e:
        print("Input a number (1, 2, 3), not a letter.", e)

if career == 1:
    mage_profile()
elif career == 2:
    knight_profile()
elif career == 3:
    assasin_profile()
turn = 0

# The loop runs as long as BOTH fighters are still standing
while player_health > 0 and enemy_health > 0:
    turn += 1

    # --- PLAYER'S TURN TO ATTACK ---
    # Damage = attack minus half of the defence, never less than 1
    player_damage = max(1, player_atk - enemy_def // 2)
    enemy_health -= player_damage

    print(f"🤠 Player Attacks! (Atk: {player_atk} vs \n Enemy Def: {enemy_def})")
    if player_damage >= 25:
        print(f"💥 CRITICAL HIT! Dealt {player_damage} damage!")
    else:
        print(f"⚔️ Dealt {player_damage} damage.")
    print(f"😈 Enemy HP: {max(0, enemy_health)}\n")

    # Check if the enemy died before they can strike back
    if enemy_health <= 0:
        break

    time.sleep(1)  # Dramatic pause between turns

    # --- ENEMY'S TURN TO ATTACK ---
    if enemy_atk == 0:
        enemy_damage = 0  # the assassin dodged
    else:
        enemy_damage = max(1, enemy_atk - player_def // 2)
    player_health -= enemy_damage

    print(f"😈 Enemy Attacks! (Atk: {enemy_atk} vs \n Player Def: {player_def})")
    if enemy_damage >= 25:
        print(f"💥 CRITICAL HIT! Dealt {enemy_damage} damage!")
    else:
        print(f"⚔️ Dealt {enemy_damage} damage.")
    print(f"🤠 Player HP: {max(0, player_health)}\n")
    if player_health <= 0:
        break
    print("-" * 40)  # Divider between rounds
    time.sleep(1)

    print(f"End of round {turn} \n  start of round {turn + 1}")
    # Reset the enemy's attack (the assassin may have changed it) and choose again
    enemy_atk = enemy_base_atk
    player_atk = random.randint(1, 30)
    player_def = random.randint(1, 15)

    if career == 1:
        mage_profile()
    elif career == 2:
        knight_profile()
    elif career == 3:
        assasin_profile()

# --- END OF GAME RESULTS ---
print("\n🏳️  BATTLE OVER 🏳️")
if player_health > 0:
    print("🏆 Victory! You defeated the enemy! Outstanding skills displayed.")
else:
    print("💀 Game Over! The enemy defeated you. Make sure you do better next time.")
