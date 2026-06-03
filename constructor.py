class student:
    def __init__(self, name, age,grade):
        self.name = name
        self.age = age
        self.grade = grade

    def introduce(self):
        return (f"Hello, my name is {self.name}, I am {self.age} years old and my grade is {self.grade}.")
student1 = student("Alice", 20, "A")
student2 = student("Bob", 22, "B")      
print(student1.introduce())
print(student2.introduce()) 

