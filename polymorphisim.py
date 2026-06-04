class Duck:
    def quack(self):
        print("Quack!")


class Person:
    def quack(self):
        print("I can quack like a duck!")   
def make_it_quack(duck):    duck.quack()
duck = Duck()
person = Person()
make_it_quack(duck) 
make_it_quack(person)   