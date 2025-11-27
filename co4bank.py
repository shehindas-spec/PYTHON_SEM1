class Bank:
    def __init__(self,acc_no,name,type,bal):
        self.acc_no=acc_no
        self.name=name
        self.type=type
        self.bal=bal
    def deposite(self,amt):
        if amt<=0:
            print("Enter a positive amt")
        else:
            self.bal+=amt
            print(f"Your balance after deposit ({self.bal})")
    def withdraw(self,amt):
        if amt<=0:
            print("Enter a positive number")
        elif amt>self.bal:
            print("Your Balance Is less")
        else:
            self.bal=self.bal-amt
            print(f"Your Account Balance Is ({self.bal})")
    def display(self):
        print(f"Account Holder name ({self.name})")
        print(f"Account Number ({self.acc_no})")
        print(f"Account Type ({self.type})")
        print(f"Account Balance ({self.bal})")
no = int(input("Enter The Bank Account Number"))
name =input("Enter The Holder Name")
type=input("Enter The Account Type")
bal=int(input("Enter The "))
usr1=Bank(no,name,type,bal)
while True:
    print("1.Deposite\n2.Withdraw\n3.Account Information\n4.Exit")
    opt=int(input("Enter the choice"))
    if opt ==1:
        amt=int(input("Entret the amount"))
        usr1.deposite(amt)
    elif opt == 2:
        amt=int(input("Enter the amount"))
        usr1.withdraw(amt)
    elif opt==3:
        usr1.display()
    elif opt==4:
        exit(0)
    else:
        print("Entre the valid number")
