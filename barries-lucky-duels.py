import random
import time

# initial stats
player_health = 100
enemy_health = 100
player_atk = random.randint(1, 35)
enemy_def = random.randint(1, 20)
enemy_atk = random.randint(1, 35)
player_def = random.randint(1, 20)
    

def mage_profile():
    mage_abilities={'lightning':random.randint(10,35),'lava splash':random.randint(10,35),'special wind':random.randint(10,35)}
    print("you have choosen to be a mage, here is a list of your abilities:\n",  [d for d in mage_abilities.keys()])
    while True:
       choose=input("choose your ability to use in this fight\n").strip().lower()
       if choose in mage_abilities.keys():
       	break
       else:
       	print("Ability not recognized, choose carefully from the abilities displayed above.")
    
    value=mage_abilities[choose]
    print("you chose this ability",choose,"with this power",value)
    global player_atk
    global player_def
    player_atk=value
    player_def=random.randint(5,15)
          

    

def knight_profile():
   print("You have chosen to become a honorary knight. Serve the crown and your kingdom well.")
   knight_abilities={"defence":("Heavy Shield",random.randint(10,35)),"attack":("Lethal Thrust",random.randint(10,35)),"all rounder":("Sword and Shield",random.randint(5,25))}
   sword_or_shield=[s for s in knight_abilities.keys()]
   print("Choose wisely from the categories below your desired ability, valiant hero!\n", sword_or_shield)
   while True:
        pick=input("Pick now and defend your honor and your kingdom\n").strip().lower()
        if pick in knight_abilities.keys():
          break
        else:
        	print("Ability not recognized, choose carefully from the abilities displayed above.")
        	
   global player_atk
   global player_def
   if pick==sword_or_shield[0]:    
          print("you have chosen this ability",knight_abilities[pick][0])
          player_def=knight_abilities[pick][1]
          player_atk=random.randint(1,15)
          
   elif pick == sword_or_shield[1]:
	        print("you have chosen this ability",knight_abilities[pick][0])
	        player_def= random.randint(5,15)
	        player_atk= knight_abilities[pick][1]
	        
   elif pick== sword_or_shield[2]:
	        print("you have chosen this ability",knight_abilities[pick][0])                                 
	        player_def=knight_abilities[pick][1]
	        player_atk= random.randint(5,25)
   
def assassin_profile():
    print("You have chosen to be a deadly assassin \n Go!!! Onwards silent stalker and take out your enemies.")  
    assassin_abilities={'toss of fate':random.randint(1,30), 'fatal strike': random.randint(15,45),'poison blade': random.randint(10,30)}
    while True:
	    select=input(f"Select well, your desired ability for this mission {[a for a in assasin_abilities.keys()]}\n").strip().lower()
	    if select in assasin_abilities.keys():
	    	break
	    else:
	    	print("Ability not recognized, choose carefully from the abilities displayed above.")
    global player_atk
    global player_def
    global enemy_atk
    if select== 'toss of fate':
	     print(f"you have chosen to use this ability toss of fate with power {assasin_abilities['toss of fate']}")
	     if assasin_abilities['toss of fate'] >=15 and assasin_abilities['toss of fate'] < 25:
	         print(f"Enemy atk: {enemy_atk}")
	         print("You have weakened enemy attack")
	         player_atk=random.randint(1,25)  	         
	         enemy_atk = max(0,enemy_atk - random.randint(5,10))
	         print(f"New Enemy Attack: {enemy_atk}")
	     elif assasin_abilities['toss of fate'] >= 25:
	     	print("You completely dodged this attack, well done you are totally on fire.")
	     	player_atk=random.randint(1,25)
	     	enemy_atk= 0
	     	
	     else:
	         player_atk=random.randint(1,20)
	         player_def=random.randint(1,10)
    elif select == 'fatal strike':
	         print(f"you have chosen to use this ability fatal strike with power {assasin_abilities['fatal strike']}")
	         player_atk=assasin_abilities['fatal strike']
	         player_def=random.randint(1,10)
    elif select == 'poison blade':
	   		print(f"you have chosen to use this ability poison blade with power {assasin_abilities['poison blade']}")
	   		if assasin_abilities['poison blade'] >=25:
	   			print("Poison has started to take effect, Poison damage + 10")
	   			player_atk= assasin_abilities['poison blade'] + 10	
	   			player_def=random.randint(1,15)
	   		else:
	   			player_atk= assasin_abilities['poison blade']
	   			player_def=random.randint(1,15)
	   			
print("⚔️ The Battle Begins! ⚔️\n")
print("Welcome to Barrie's Game Young Adventurer!\n")
print("choose your destiny now!\n ")
print("choose to be a:1.Sorcerer/mage 2.Knight of honour 3.A deadly Assasin")
while True:
  try:
    career=int(input("input career path now, choose either option 1,2 or 3\n"))
    if career <=0 or career >3:
    	print("choose a career between 1 to 3")   
    else:
        break
  except ValueError as e:
    	print("input a number(1,2,3), not a letter.",e)
    	
if career ==1:
  while True:
     player_name=input("Input your mage name here: ").strip()
     if len(player_name)==0:
	      print("Input a valid user name")
	      continue
     break
  mage_profile()

elif career== 2:
  while True:
     player_name=input("Input your Knight name here: ").strip()
     if len(player_name)==0:
      	   continue
     break
  knight_profile()
elif career== 3:
  while True:
	  player_name=input("Input your Assasin name here: ").strip()
	  if len(player_name)==0:
      	   continue
	  break
  assassin_profile()	     	
turn=0
  
   #The loop runs as long as BOTH fighters are still standing
  # --- PLAYER'S TURN TO ATTACK ---
while player_health > 0 and enemy_health > 0: 
    turn+=1

    # Calculate damage dealt to enemy
    player_damage=(player_atk/enemy_def)*5
    enemy_health -= player_damage 
    print(f"🤠 {player_name} Attacks! (Atk: {player_atk} vs \n Enemy Def: {enemy_def})")
    if player_damage >= 30:
        print(f"💥 CRITICAL HIT! Dealt {player_damage:.2f} damage!")
    else:
        print(f"⚔️ Dealt {player_damage:.2f} damage.")
    print(f"😈 Enemy HP: {max(0, enemy_health):.2f}\n")
    
    if enemy_health <=0:
    	break
    
        
    time.sleep(2) #  pause between turns
    
    # --- ENEMY'S TURN TO ATTACK ---
    
    # Calculate damage dealt to player
    
    enemy_damage=(enemy_atk/
    player_def)*5
    player_health -= enemy_damage
    
    print(f"😈 Enemy Attacks! (Atk: {enemy_atk} vs \n Player Def: {player_def})")
    if enemy_damage >= 30:
        print(f"💥 CRITICAL HIT! Dealt {enemy_damage:.2f} damage!")
    else:
        print(f"⚔️ Dealt {enemy_damage:.2f} damage.")
    print(f"🤠 Player HP: {max(0, player_health):.2f}\n")
    if player_health<=0:
     	break
    print("-" * 40) # Divider between rounds
    time.sleep(2)
    
    
   
    
    print(f"End of round {turn} \n  start of round {turn+1}")
    if turn > 0:
        player_atk=random.randint(1, 35)
        enemy_atk=random.randint(1, 35)
        enemy_def = random.randint(1, 20)
        player_def = random.randint(1, 20)
 
        
        if career == 1:
           mage_profile()
        elif career == 2:
           knight_profile()
        elif career== 3:
        	assasin_profile()	   
                
   
  
        
  
        
# --- END OF GAME RESULTS ---
print("\n🏳️  BATTLE OVER 🏳️")
if player_health > 0:
    print(f"🏆 Victory! {player_name} defeated the enemy! Outstanding skills displayed.")
elif enemy_health > 0:
    print("💀 Game Over! The enemy defeated you. Make sure you do better next time.")
