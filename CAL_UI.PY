
import os
import time

balance = 0.0


# ---------- CLI DESIGN ----------

WIDTH = 48

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def line():
    print("+" + "-" * WIDTH + "+")


def header():
    clear_screen()
    line()
    print("|" + " " * WIDTH + "|")
    print("|" + "          PYTHON BANKING SYSTEM          |")
    print("|" + "          SECURE BANK TERMINAL           |")
    print("|" + " " * WIDTH + "|")
    line()


def message(text, status="INFO"):
    print()
    line()
    print(f"|  [{status}]")
    print(f"|  {text}")
    line()


def show_balance():
    print()
    line()
    print("|" + "             ACCOUNT SUMMARY             |")
    line()
    print(f"|  Available Balance: PKR {balance:,.2f}")
    line()


# ---------- TRANSACTIONS ----------

def deposit_money():
    global balance

    print("\n--- DEPOSIT MONEY ---")

    try:
        amount = float(input("Enter Deposit Amount (PKR): "))

        if amount <= 0:
            message("Please enter a valid amount.", "ERROR")
            return

        print(f"\n  Deposit Amount: PKR {amount:,.2f}")
        print(f"  Current Balance: PKR {balance:,.2f}")

        alert = input("\nConfirm Transaction? (y/n): ").lower()

        if alert == 'y':
            balance += amount
            message(
                f"Deposit Successful! New Balance: PKR {balance:,.2f}",
                "SUCCESS"
            )
        else:
            message("Deposit transaction cancelled.", "CANCELLED")

    except ValueError:
        message("Invalid input! Enter numbers only.", "ERROR")


def withdraw_money():
    global balance

    print("\n--- WITHDRAW MONEY ---")

    try:
        amount = float(input("Enter Withdrawal Amount (PKR): "))

        if amount <= 0:
            message("Please enter a valid amount.", "ERROR")
            return

        if amount > balance:
            message("Insufficient balance!", "ERROR")
            return

        print(f"\n  Withdrawal Amount: PKR {amount:,.2f}")
        print(f"  Current Balance: PKR {balance:,.2f}")

        alert = input("\nConfirm Transaction? (y/n): ").lower()

        if alert == 'y':
            balance -= amount
            message(
                f"Withdrawal Successful! New Balance: PKR {balance:,.2f}",
                "SUCCESS"
            )
        else:
            message("Withdrawal transaction cancelled.", "CANCELLED")

    except ValueError:
        message("Invalid input! Enter numbers only.", "ERROR")


# ---------- MAIN MENU ----------

def show_menu():
    print()
    line()
    print("|" + "                 MAIN MENU                |")
    line()
    print("|                                          |")
    print("|   [1]  View Account Balance              |")
    print("|   [2]  Deposit Money                     |")
    print("|   [3]  Withdraw Money                    |")
    print("|   [4]  Exit Application                  |")
    print("|                                          |")
    line()


def exit_program():
    print()
    line()
    print("|" + "       THANK YOU FOR BANKING WITH US      |")
    print("|" + "             SESSION CLOSED               |")
    line()


# ---------- APPLICATION ----------

while True:

    header()
    show_balance()
    show_menu()

    try:
        choice = int(input("\n  Select an option [1-4]: "))

        match choice:

            case 1:
                show_balance()
                input("\nPress Enter to continue...")

            case 2:
                deposit_money()
                input("\nPress Enter to continue...")

            case 3:
                withdraw_money()
                input("\nPress Enter to continue...")

            case 4:
                exit_program()
                break

            case _:
                message("Invalid selection! Choose between 1 and 4.", "ERROR")
                time.sleep(1.5)

    except ValueError:
        message("Please enter a valid menu number.", "ERROR")
        time.sleep(1.5)
