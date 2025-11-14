import random

# Base Character class
class Character:

    def __init__(self, name, health, attack_power):

        self.name = name

        self.health = health

        self.attack_power = attack_power

        self.max_health = health  
        

    def attack(self, opponent):
        #check the evade
        if getattr(opponent,'evade_next',False):
            
            print(f"{opponent.name} is evaded the attack.")
            
            opponent.evade_next= False
            
            return
         
        #check the shield
        if getattr(opponent,'shielded',False):
            
            print(f"{opponent.name} is shielded thand takes no attack.")
            
            opponent.evade_next= False
            return


        print(f"{self.name} attacks {opponent.name} for {self.attack_power} damage!")
        
        #Random attack
        damage = random.randint(self.attack_power - 5, self.attack_power +5)
        
        opponent.health -= damage
        
        print(f"{self.name} attacks {opponent.name} for {damage} damage.")

        # check if the opponent is defeated
        if opponent.health <= 0:

            print(f"{opponent.name} has been defeated!")


    def display_stats(self):

        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")


    def heal(self):
        
        heal_amount =15
        
        self.health += heal_amount
        
        if self.health > self.max_health:
            
            self.health =self.max_health
            
        print(f"{self.name} heals for {heal_amount},current health: {self.health}/{self.max_health}")
        
        
# Warrior class (inherits from Character)
class Warrior(Character):

    def __init__(self, name):

        super().__init__(name, health=140, attack_power=25)

    def special_ability(self,opponent):
        
        print(f"{self.name} uses Power Strike .")
        
        opponent.health -= self.attack_power +10
        
    def second_ability(self,opponent):
         
       print(f"{self.name} uses Shield Bash.")
       opponent.health -= 10

# Mage class (inherits from Character)

class Mage(Character):

    def __init__(self, name):

        super().__init__(name, health=100, attack_power=35)
    
    def special_ability(self,opponent):
        
       print(f"{self.name} uses Fireball")
       
       opponent.health -= self.attack_power
       
    def second_ability(self,opponent):
         
       print(f"{self.name} uses Ice Blast.")
       opponent.health -= 15


# EvilWizard class (inherits from Character)

class EvilWizard(Character):

    def __init__(self, name):

        super().__init__(name, health=150, attack_power=15)
        
    def special_ability(self,opponent):
        
       print(f"{self.name} uses Dark_cruse")
       
       opponent.health -= 25


    def regenerate(self):

        self.health += 5

        print(f"{self.name} regenerates 5 health! Current health: {self.health}")



# Create Archer class
class Archer(Character):
    
    def __init__(self,name):
        
     super().__init__(name,health=90,attack_power=30)
     self.evade_next=False
     
    def special_ability(self,opponent):
         
       print(f"{self.name} uses Quick_Shot.")
       opponent.health -= self.attack_power
       
       opponent.health -= self.attack_power

    def second_ability(self,opponent):
         
       print(f"{self.name} uses Evades.")
       self.evade_next= True
       
   
# Create Paladin class 
class Paladin(Character):
    
    def __init__(self,name):
        
        super().__init__(name,health=80, attack_power=20)
        self.shielded= False
        
    def special_ability(self,opponent):
        
       print(f"{self.name} uses Holy_Strike")
       
       opponent.health -= self.attack_power +15
       
    def second_ability(self,opponent):
         
       print(f"{self.name} uses Divine_Shield")
       self.shielded = True
       
    

# Charcter selection
def create_character():

    print("Choose your character class:")

    print("1. Warrior")

    print("2. Mage")

    print("3. Archer") 

    print("4. Paladin")  

    class_choice = input("Enter the number of your class choice: ")

    name = input("Enter your character's name: ")

    if class_choice == '1':

        return Warrior(name)

    elif class_choice == '2':

        return Mage(name)

    elif class_choice == '3':

        return Archer(name)

    elif class_choice == '4':

        return Paladin(name)

    else:

        print("Invalid choice. Defaulting to Warrior.")

        return Warrior(name)


#Battle System
def battle(player, wizard):

    while wizard.health > 0 and player.health > 0:

        print("\n--- Your Turn ---")

        print("1. Attack")

        print("2. Use Special Ability")

        print("3. Heal")

        print("4. View Stats")
        
        print("5. Second Ability")
        

        choice = input("Choose an action: ")

        if choice == '1':

            player.attack(wizard)

        elif choice == '2':

           player.special_ability(wizard)

        elif choice == '3':

            player.heal()

        elif choice == '4':

            player.display_stats()
            
        elif choice == '5':
            player.second_ability(wizard)

        else:

            print("Invalid choice. Try again.")


        if wizard.health > 0:

            wizard.regenerate()

            wizard.attack(player)

        #Check if Player is defeated  
        if player.health <= 0:

            print(f"{player.name} has been defeated!")

            break

    #Check if Wizard is defeated        
    if wizard.health <= 0:

        print(f"The wizard {wizard.name} has been defeated by {player.name}!")

#Main
def main():

    player = create_character()

    wizard = EvilWizard("The Dark Wizard")

    battle(player, wizard)

if __name__ == "__main__":

    main()

