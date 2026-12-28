import random

symbols = {
    "cherry": "🍒",
    "lemon": "🍋",
    "bell": "🔔",
}

balance = 1000


def spin_roll():
    roll = []

    for spinit in range(3):
        spin = random.choice(list(symbols.values()))
        roll.append(spin)

    return roll


def win_loss(x, selected):
    if x.count(selected) == 3:
        return "Jackpot"
    elif x.count(selected) == 2:
        return "Win"
    else:
        return "You Lost"


def balance_logic(outcome, bet):
    if outcome == "Jackpot":
        return bet * 3
    elif outcome == "Win":
        return bet * 2
    else:
        return 0


def choice(x):
    match x:
        case 1:
            return "🍒"
        case 2:
            return "🍋"
        case 3:
            return "🔔"


def print_roll(roll):
    print(" | ".join(roll))


def main():
    global balance

    while balance > 0:

        print(f"\nCurrent Balance: {balance}")

        bet = input("Enter the amount to bet (Q to quit): ")

        if bet.lower() == "q":
            break

        if not bet.isdigit():
            print("Enter a valid number!")
            continue

        bet = int(bet)

        if bet < 1 or bet > balance:
            print("Invalid bet amount!")
            continue

        print("\nSelect your symbol:")
        print('1. 🍒')
        print('2. 🍋')
        print('3. 🔔')

        inp = input("Your selection: ")

        if not inp.isdigit() or int(inp) not in (1, 2, 3):
            print("Invalid symbol selection!")
            continue

        inp_result = choice(int(inp))

        balance -= bet

        result = spin_roll()

        outcome = win_loss(result, inp_result)

        credit = balance_logic(outcome, bet)

        balance += credit

        print("\nYour Spin:")
        print_roll(result)

        print(f"Selected Symbol: {inp_result}")
        print(f"Outcome: {outcome}")
        print(f"Payout: {credit}")
        print(f"Remaining Balance: {balance}")


if __name__ == "__main__":
    main()