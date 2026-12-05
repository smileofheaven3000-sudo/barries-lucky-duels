import random
import time

# Initials
player_health = 100
enemy_health = 100
player_atk = random.randint(1, 50)
enemy_def = random.randint(1, 20)
enemy_atk = random.randint(1, 50)
player_def = random.randint(1, 20)
    
turns=0
    
mage_abilities={'lightning':random.randint(10,50),'lava splash':random.randint(10,50),'special wind':random.randint(10,50)}


def knight_profile():
   print("You have chosen to become a honorary knight. Serve the crown and your kingdom well.")
   knight_abilities={"defence":("Heavy Shield",random.randint(15,30)),"attack":("Lethal Thrust",random.randint(10,50)),"all rounder":("Sword and Shield",random.randint(15,35))}
   sword_or_shield=[s for s in knight_abilities.keys()]
   print("Choose wisely from the categories below your desired ability, valiant hero!", sword_or_shield,knight_abilities["defense"][0],sword_or_shield[0],)
   pick=str(input("Pick now and defend your honor and your kingdom")).strip().lower()
   print(pick in knight_abilities.keys(),pick=="defense",knight_abilities[pick][1])
   if pick in knight_abilities:
       if pick==sword_or_shield[0]:    
          print("you have chosen this ability",knight_abilities[pick][0])
          global player_def
          player_def=knight_abilities[pick][1]
          global player_atk
          player_atk=random.randint(1,40)
          
       elif pick == sword_or_shield[1]:
	        print("you have chosen this ability",knight_abilities[pick][0])
	        global player_def
	        player_def= random.randint(1,20)
	        global player_atk
	        player_atk= knight_abilities[pick][1]
       elif pick== sword_or_shield[2]:
	        print("you have chosen this ability",knight_abilities[pick][0])
	        global player_def
	        player_def= knight_abilities[pick][1]
	        global player_atk
	        player_atk= knight_abilities[pick][1]

print("⚔️ The Battle Begins! ⚔️\n")
print("choose your destiny now! Young adventurer ")
print("choose to be a:1.Sorcerer/mage 2.Knight of honour 3.A deadly Assasin")
while True:
  try:
    career=int(input("input career path now, choose either option 1,2 or 3"))
    if career <=0 or career >3:
    	print("choose a career between 1 to 3")   
    else:
        break
  except ValueError as e:
    	print("input a number(1,2,3), not a letter.",e)
    	
if career ==1:
    print("you have choosen to be a mage, here is a list of your abilities:",   mage_abilities.keys())
 
    choose=str(input("choose your ability to use in this fight")).strip().lower()
    if choose in mage_abilities.keys():
          value=mage_abilities.get(choose)
          print("you chose this ability",choose,"with this power",value)
          player_atk=value
          player_def=10

elif career== 2:
   knight_profile()	     	
turn=0
  
   #The loop runs as long as BOTH fighters are still standing
  # --- PLAYER'S TURN TO ATTACK ---
while player_health > 0 and enemy_health > 0: 
    turn+=1

    # Calculate damage dealt to enemy
    player_damage=(player_atk/enemy_def)*10
    enemy_health -= player_damage
  
    
    print(f"🤠 Player Attacks! (Atk: {player_atk} vs \n Enemy Def: {enemy_def})")
    if player_damage >= 30:
      
        print(f"💥 CRITICAL HIT! Dealt {player_damage:.2f} damage!")
    else:
        print(f"⚔️ Dealt {player_damage:.2f} damage.")
    print(f"😈 Enemy HP: {max(0, enemy_health):.2f}\n")
    
    if enemy_health <=0:
    	break
    
        
    time.sleep(1) # Dramatic pause between turns
    
    # --- ENEMY'S TURN TO ATTACK ---
    
    # Calculate damage dealt to player
    
    enemy_damage=(enemy_atk/player_def)*10
    player_health -= enemy_damage
    
    print(f"😈 Enemy Attacks! (Atk: {enemy_atk} vs \n Player Def: {player_def})")
    if enemy_damage >= 20:
        print(f"💥 CRITICAL HIT! Dealt {enemy_damage:.2f} damage!")
    else:
        print(f"⚔️ Dealt {enemy_damage:.2f} damage.")
    print(f"🤠 Player HP: {max(0, player_health):.2f}\n")
    if player_health<=0:
     	break
    print("-" * 40) # Divider between rounds
    time.sleep(1)
    
    
   
    
    print(f"End of round {turn} \n  start of round {turn+1}")
    if turn > 0:
        player_atk=random.randint(1, 50)
        enemy_atk=random.randint(1, 50)
        enemy_def = random.randint(1, 20)
        player_def = random.randint(1, 20)
 
        
        if career == 1:
             mage_abilities={'lightning':random.randint(10,50),'lava splash':random.randint(10,50),'special wind':random.randint(10,50)}
             abilities= [ability for ability in mage_abilities]
             print(abilities)
             choose=str(input("choose  ability to use in the next rounds")).strip().lower()
             if choose in mage_abilities.keys():
               value=mage_abilities.get(choose)
               print("you chose this ability",choose,"with this power",value)
               player_atk=value
               player_def=10
        elif career == 2:
           knight_profile()
             
                
    # Check if enemy died before they can strike back
  
        
  
        
# --- END OF GAME RESULTS ---
print("\n🏳️  BATTLE OVER 🏳️")
if player_health > 0:
    print("🏆 Victory! You defeated the enemy! Outstanding skills displayed.")
elif enemy_health > 0:
    print("💀 Game Over! The enemy defeated you. Make sure you do better next time.")
