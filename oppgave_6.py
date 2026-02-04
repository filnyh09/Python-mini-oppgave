class Character():
    
    def __init__(self, name, hp):
        self.name = str(name)
        self.hp = int(hp)
    
    def take_damage(self, amount):
        self.hp -= amount
    
    def is_alive(self):
        if self.hp > 0:
            print(f"{self.name} is alive")
        else:
            print(f"{self.name} is dead")

Player = Character("Hero", 100)
Enemy = Character("Goblin", 30)

for i in range(3):
    print(f"{Player.name} attacks {Enemy.name} for 10 damge.")
    Enemy.take_damage(10)
    Enemy.is_alive()