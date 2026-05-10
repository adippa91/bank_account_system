from Bank_Account import BankAccount
accounts = {}
while True:
    try:
        obj = int(input("What would you like to do \n"
                        "1)Create Account\n"
                        "2)Deposit\n"
                        "3)Withdraw\n"
                        "4)Information\n"
                        "5)Exit\n"
                        ))
    except ValueError:
        print("Please select a valid option")
        continue
    if obj == 1:
        try:
            new_account = BankAccount(input("Enter your name: "), int(input("Enter your balance: ")))
            accounts[new_account.owner] = new_account
        except ValueError:
            print("You must be dumb twin")
            continue
    elif obj == 2:
        name = input("What is the name under which your account is created? ")
        if name in accounts:
            accounts[name].deposit(int(input("Enter your deposit amount: ")))
        else:
            print("That account does not exist")
        continue
    elif obj == 3:
        name = input("What is the name under which your account is created? ")
        if name in accounts:
            accounts[name].withdraw(int(input("Enter your withdraw amount: ")))
        else:
            print("That account does not exist")
            continue
    elif obj == 4:
        name = input("What is the name under which your account is created? ")
        if name in accounts:
            accounts[name].info()
        else:
            print("That account does not exist")
            continue
    elif obj == 5:
        print("Thank you for your time")
        break






