class Player():
    def __init__(self,name,health):
        self.name = name
        self.health = health

    def showhealth(self):
        print("health is :",self.health,"%")

p1 = Player("sidharth","90")
print(p1.name)
p1.showhealth()

