account_balance = 1000000000

def display_menu():
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

def check_balance():
    return account_balance

def deposit_balance(amount):
    global account_balance
    if amount > 0:
        account_balance += amount
    else:
        print("Please, Enter valid amount")

def withdraw_balance(amount):
    global account_balance
    if amount > 0 and amount <= account_balance: 
        account_balance -= amount
        print(f"You have withdrawn an amount of R.S {amount} from your bank account and your remaining balance is {account_balance}")
    else:
        print("Your balance is not sufficient")
        print(f"Your current balance is {account_balance}")

def exit(text):
    if text == "exit":
        print("You have been logged out.")

saved_pin = 1234
pin_attempt = 0
print("\n************* Welcome to ATM *************\n")
entered_pin = int(input("Please, Enter your pin: "))
pin_attempt += 1
# user_select = input(f"{display_menu()} \n Select an option: \n ")
if saved_pin == entered_pin and pin_attempt <= 3:
        print("You have entered correct pin!")
        print("\n************* Welcome Back *************\n")
    # if pin_attempt <= 3:
        while True:
            print("\n************* Select Menu *************\n")
            display_menu()
            print()
            select_menu = int(input("Enter number according to menu: "))
            if select_menu == 1 and select_menu < 4:
                print(f"Your current balance is {check_balance()}")
            elif select_menu == 2 and select_menu < 4:
                amount = int(input("Enter amount: "))
                deposit_balance(amount)
                print(f"You have deposited {amount} in your bank account and your account balance is {account_balance}")
            elif select_menu == 3 and select_menu < 4:
                amount = int(input("Enter amount: "))
                withdraw_balance(amount)
            elif select_menu == 4 and select_menu <= 4:
                txt = "exit"
                exit(txt)
                # print("You have logout.")
                break
            else:
                print("Please, Enter valid number from given menu.")
    # else:
    #     print("You have failed 3 attempts.")
    #     print("Please, try again after 24 hours.")
else:
    print("You have entered wrong pin.")
    if pin_attempt == 1 and pin_attempt < 3:
        print(f"You have attempted {pin_attempt} time and you have {3-pin_attempt} remaining attempts")
        print("Please, try agin")
    else:
        print(f"You have attempted {pin_attempt} times and you have {3-pin_attempt} remaining attempts")
        
