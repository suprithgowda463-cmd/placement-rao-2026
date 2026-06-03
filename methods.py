class bankaccount:
    intrest_rate = 0.05
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposit of {amount} successful. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
            print(f"Withdrawal of {amount} successful. New balance: {self.balance}")
account1 = bankaccount("Alice", 1000)   
account2 = bankaccount("Bob", 500)
account1.deposit(200)
account1.withdraw(150)
account2.deposit(300)
account2.withdraw(100)
