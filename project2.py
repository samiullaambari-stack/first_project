# print("BANK ACCOUNT SYSTEM")
# # account_holder=input("enter the name of account holder :- ")
# # account_number=int(input("enter the account number :- "))
# # balance=in
# class BankAccount:
#     def __init__(self,account_holder,account_number,balance):
#         self.account_holder=account_holder
#         self.account_number=account_number
#         self.balance=balance
 
#     def deposite(self,amount,balance):
#         self.amount=amount
#         self.balance=balance
#         add=balance+amount
#         return add
#     def withdraw(self,amount,balance):
#         self.amount=amount
#         minus=balance-amount
#         return minus
#     def check_blance(self,balance):
        
#         return balance
    
#     def display_account_details(self):
#         print(f"the name of account holder is {self.account_holder} and is account number {self.account_number} is current balance is {self.balance}")


# obj1=BankAccount("samiulla",9972660992,10000)
# print(obj1.account_holder)

# obj1.display_account_details()

# print(obj1.deposite(2000,10000))
# print(obj1.withdraw(1000,10000))
# print(obj1.check_blance(10000))

class Bankaccount:
    def __init__(self,account_holder,account_number,balance):
        self.account_holder=account_holder
        self.account_number=account_number
        self.balance=balance

    def deposit(self,amount):
        self.balance +=amount
        print(f"deposite {amount} new balance {self.balance}")
        return self.balance
    
    def withdraw(self,amount):
        if amount > self.balance:
            print("insufficient funds")
            return self.balance
        self.balance-=amount
        print(f"withdrawal {amount} new blance {self.balance}")
        return self.balance
    
    def check_balance(self):
        print(f"current balance {self.balance}")
        return self.balance
    
    def displays_account_details(self):
        print(f"account holder {self.account_holder}\n,account number {self.account_number}\n,current balance {self.balance}")

obj1=Bankaccount("sami",5655565656,10000)
print(obj1.account_holder)

obj1.displays_account_details()

obj1.deposit(5000)
obj1.withdraw(2000)
obj1.check_balance()

obj2=Bankaccount("shahista",222020202020,25000)

print(obj2.account_holder)
obj2.displays_account_details()
obj2.deposit(3000)
obj2.withdraw(50000)