class animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating."    
    def sleep(self):        return f"{self.name} is sleeping."
class dog(animal):
    def bark(self):
        return f"{self.name} says Woof!"    
dog1 = dog("Buddy")
print(dog1.eat())
print(dog1.sleep())
print(dog1.bark())  
cat1 = animal("Whiskers")
print(cat1.eat())
print(cat1.sleep())     
