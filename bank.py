class Bank:
    def __init__(self, acc_no, name, type, bal):
        self.acc_no = acc_no
        self.name = name
        self.type =type
        self.bal = bal

    def deposit(self, amt):
        if amt <= 0:
            print("it should be an positive number")
        else:
            self.bal += amt
            print("your current balance is", self.bal)
    def withdraw(self, amt):
        if amt <= 0:
            print("it should be an positive number")
        elif amt > self.bal:
            print("insufficient balance")
        else:
            self.bal -= amt
            print("your current balance is",self.bal)
    def display(self):
        print(f"account no:{self.acc_no}")
        print(f"account holder:{self.name}")
        print(f"account type:{self.type}")
        print(f"account balance:{self.bal}")

no = int(input("enter the acc no"))
name = (input("enter your name"))
type = input("enter the acc type")
bal = int(input("enter the balance"))
usr1 = Bank(no, name, type,bal)
while True:
    print("\n 1)deposit\n 2)withdrawal\n3)account info\n4)exit\n")
    opt = int(input("enter the option"))
    if opt == 1:
        amt = int(input("enter your amount"))
        usr1.deposit(amt)
    elif opt ==2:
        amt = int(input("enter the withdrawal amount"))
        usr1.withdraw(amt)
    elif opt == 3:
        usr1.display()
    elif opt == 4:
        exit(0)
    else:
        print("invalid option")

