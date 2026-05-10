class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner}\nDeposited : {amount:,} , New balance : {self.balance:,}")

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"{self.owner}, dawg you got insufficient funds")
        else:
            self.balance -= amount
            print(f"{self.owner}\nWithdrawn : {amount:,} , New balance : {self.balance:,}")
    def info(self):
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.balance:,}")
