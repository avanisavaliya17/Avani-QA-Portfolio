class Bank:

    def openAccount(self,acno,cname,balance):
        self.acno=acno
        self.cname=cname
        self.balance=balance
        print("Hello ",cname,", Your Account Number ",acno," Is Opened with ",balance," Rs.")
    def deposit(self,amount):
        self.balance=self.balance+amount
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance=self.balance-amount
        else:
            print("Sorry You need another ",amount-self.balance," Rs.")
    def checkBalance(self):
        print("Current Balance : ",self.balance)
b1=Bank()

acno=int(input("Enter Account Number : "))
cname=int(input("Enter Customer Number : "))
balance=int(input("Enter Initial Balance : "))

b1.openAccount(acno,cname,balance)

while True:

    print("*"*50)
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")
    print("*"*50)

    choice=int(input("Enter your Choice : "))

    if choice==1:
        amount=int(input("Enter Deposit Amount : "))
        b1.deposit(amount)
    elif choice==2:
        amount=int(input("Enter Withdraw Amount : "))
        b1.withdraw(amount)
    elif choice==3:
        b1.checkBalance()
    elif choice==4:
        print("Thankyou for using our services.")
        print("*"*50)
        break
    else:
        print("Invalid Choice. Please try again.")
        print("*"*50)
        
'''
Output:-

Enter Account Number : 7990702456
Enter Customer Number : 7990987
Enter Initial Balance : 1000
Hello  7990987 , Your Account Number  7990702456  Is Opened with  1000  Rs.
**************************************************
1. Deposit
2. Withdraw
3. Check Balance
4. Exit
**************************************************
Enter your Choice : 1
Enter Deposit Amount : 890
**************************************************
1. Deposit
2. Withdraw
3. Check Balance
4. Exit
**************************************************
Enter your Choice : 2
Enter Withdraw Amount : 45
**************************************************
1. Deposit
2. Withdraw
3. Check Balance
4. Exit
**************************************************
Enter your Choice : 3
Current Balance :  1845
**************************************************
1. Deposit
2. Withdraw
3. Check Balance
4. Exit
**************************************************
Enter your Choice : 4
Thankyou for using our services.
**************************************************
'''
