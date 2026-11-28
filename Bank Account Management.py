#
print("----Wel come to SBI----")
print("---Thank yor to chooseing our branch -----")
class sbi:
    def __init__(self):
        self.name=input("Enter Account holder name:- ")
        self.account_number = input("Enter account number: ")
        self.balance=int(input("Enter your total balance:- "))
    def deposit(self):
        self.amount=int(input("Enter deposit amount:- "))
        if self.amount > 0:
            self.balance+=self.amount
            print("Deposit successful!")
        else:
            print("Invalid amount.")
    def withdraw(self):
        self.amount=int(input("Enter withdraw amount:-"))
        if  self.amount <=0 :
            print("Invalid amount ")
        elif self.amount >=self.balance:
            print("Insufficient balance ")
        else:
            self.balance-=self.amount
            print("Withdraw successful!")
    def show_balance(self):
        print(f"Account holder: {self.name}")
        print(f"Total balance {self.balance}")
    def transfer(self,recever):
        name=input("Enter recever name")
        account_number=input("Enter Account number ")
        if recever.name==name:
            if recever.account_number== account_number:
                self.amount=int(input("Enter transfer amount:-"))
                if 0 < self.amount <= self.balance:
                    self.balance -= self.amount
                    recever.balance += self.amount
                    print("Transfer successful!")
                else:
                    print("Invalid amount or insufficient balance")
            else:
                print("Account_number not match")
        else:
            print("Name not match")
            
obj=sbi()
obj2=sbi()
current=obj
while True:
    print("\n----Option-----")
    print("1 - Switch account")
    print("2 - Chack balance")
    print("3 - Withdraw balance")
    print("4 - deposit balance")
    print("5- Transfer")
    print("6- exist")
    n=int(input("Enter :-"))
    if n == 1:
        if current == obj:
            current = obj2
        else:
            current = obj
        print("Account switched successfully!")
   
    elif n==2:
        current.show_balance()
    elif n==3:
        current.withdraw()
        current.show_balance()
        
    elif n==4:
        current.deposit()
        current.show_balance()
    elif n==5:
        if current == obj:
            current.transfer(obj2)
            current.show_balance()
            obj2.show_balance()
        else:
            current.transfer(obj)
            current.show_balance()
            obj.show_balance()
            
    elif n==6:
        print("Thank you to visit our branch .... ")
        break
    else:
        print("You not enter your option")

