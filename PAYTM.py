Balance = 100000.0
pin = "1234"
transactions = {}
transactions_history=[]

def verify():
    chance=3
    while chance>0:
        Uin=input("enter pin: ")
        if Uin==pin:
            return True
        else:
            print(" Are you mad ")
            chance-=1
    print(" You enter wrong pin 3 times")
    return False

def balance():
    print("\n"+"="*50)
    print("                    BALANCE")
    print("="*50)
    if verify():
        print("BALANCE: ", Balance)
    else:
        print("\n•Enter right pin then check the balance")
        atm()

def withdraw():
    global Balance
    print("\n"+"="*50)
    print("                    debited amount")
    print("="*50)
    if verify():
        print("BALANCE: ", Balance)
        amount=float(input("Enter the amount you want tot withdraw? "))
        if amount <= 0:
            print("dont do this again")
        elif amount > Balance:
            print("error")
        else:
            Balance -= amount
            current_withdraw= {
                "Type": "Withdraw",
                "Amount": amount,
                "New Balance": Balance
            }
            transactions_history.append(current_withdraw)
            print("successfully debited ", amount, "| New Balance:", Balance)

    else:
        print("\n•Enter right pin then check the balance")
        atm()

def deposit():
    global Balance
    print("\n"+"="*50)
    print("                    credit amount")
    print("="*50)
    if verify():
        print("BALANCE: ", Balance)
        amount=float(input("deposit ? "))
        if amount <= 0:
            print("error")
        else:
            Balance += amount
            current_deposit= {
                "Type": "Deposit",
                "Amount": amount,
                "New Balance": Balance
            }
            transactions_history.append(current_deposit)
            print("successfully credit ", amount, "| New Balance:", Balance)

    else:
        print("\n•Enter right pin then check the balance")
        atm()

def state():
    print("\n"+"="*50)
    print("                    STATEMENT")
    print("="*50)
    if verify():
        print(transactions_history)

    else:
        print("\n•Enter right pin then check the balance")
        atm()


def atm():
    print("="*30+"\n       WELCOME TO PyATM\n"+ "="*30)
    while True:
        print("\n┌─────────────────────────────┐")
        print("│         MAIN MENU             │")
        print("├───────────────────────────────┤")
        print("│  1. Check Balance             │")
        print("│  2. debited amount            │")
        print("│  3. credit amount             │")
        print("│  4. Statement                 │")
        print("│  5. process complete          │")
        print("└───────────────────────────────┘")

        choice = int(input("What you want? "))
        if 1 <= choice <= 5:
            if   choice == 1: balance()
            elif choice == 2: withdraw()
            elif choice == 3: deposit()
            elif choice == 4: state()
            elif choice == 5:
                print("\n  Thank you")
                break

atm()
