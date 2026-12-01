# encapsulation means binding the data and methods 
# dont give direct access to data
# private variable not directly accessible defined by __variable

class BankAccount:

    def __init__(self, name, __balance):
        self.name = name
        self.__balance = __balance # private variable

    # getter accessing private variable
    def getbalance(self):
        # rate limiting
        return self.__balance

    def deposit(self, amount_to_be_deposited):
        self.__balance += amount_to_be_deposited
        print("Amount Deposited, updated balance: ", self.__balance)

    def withdraw(self, amount_to_be_withdraw):
        if amount_to_be_withdraw > self.__balance:
            print("Insufficiant balance")
            return
        else:
            self.__balance -= amount_to_be_withdraw
            print("Amount withdrawn, updated balance: ", self.__balance)
        


account1 = BankAccount("Aditya", 9999)
print(account1.name)
account1.__balance = 1100000100
print(account1.getbalance())
# account1.deposit(6000)
print(account1.deposit(6000))
print(account1.withdraw(1000))
print(account1.getbalance())