
balance = 0


def show_balance():
    print(f'Your Current Balance is = {balance}')


def deposit_money():

    # @override  balance 
    global balance   

    amount = float(input('Enter Amount to Deposit = '))
    if amount <= 0:
        print('Please enter a valid amount.')
        return

    alert = input(f'Are you sure you want to deposit {amount}? (y/n) ').lower()

    if alert == 'y':
        balance += amount
        print(f'Balance after deposit is {balance}')

    else:
        print('Transaction Cancelled')


def withdraw_money():
    global balance

    amount = float(input('Enter Amount to Withdraw = '))

    if amount <= 0:
        print('Please enter a valid amount.')
        return

    if amount > balance:
        print('Insufficient Balance!')
        return

    alert = input(f'Are you sure you want to withdraw {amount}? (y/n) ').lower()

    if alert == 'y':
        balance -= amount
        print(f'Balance after withdrawal is {balance}')

    else:
        print('Transaction Cancelled')


def exit_program():
    print('Thank you for using our Banking Program!')


def switch(x):
    match x:
        case 1:
            show_balance()
        case 2:
            deposit_money()
        case 3:
            withdraw_money()
        case 4:
            return False
        case _:
            print('Invalid Choice!')

    return True


while True:

    choice = int(input(
        '\n1. SHOW BALANCE'
        '\n2. DEPOSIT'
        '\n3. WITHDRAW'
        '\n4. EXIT'
        '\nEnter your choice = '
    ))

    if switch(choice) == False:
        exit_program()
        break
