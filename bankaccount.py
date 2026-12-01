class BankAccount:

    def __init__(self, name, id):
        self.name = name
        self.id = id
        self.balance = 0

    def printbalance(self):
        print(self.balance)

account1 = BankAccount("Aditya", 9999)
account1.balance = 1000000000
account1.id = 187242

print(account1.printbalance())
print(account1.id)