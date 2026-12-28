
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


def balance_logic(x, bet):
    if x == "Jackpot":
        return bet * 3
    elif x == "Win":
        return bet * 2
    else:
        return 0


def print_roll(roll):
    print("\n       +-------------------+")
    print("       |                   |")
    print(f"       |   {'  |  '.join(roll)}   |")
    print("       |                   |")
    print("       +-------------------+")


def choice(x):
    match x:
        case 1:
            return "🍒"
        case 2:
            return "🍋"
        case 3:
            return "🔔"


def main():
    global balance

    print("=" * 40)
    print("       🎰 PYTHON SLOT MACHINE 🎰")
    print("=" * 40)

    while balance > 0:

        print(f"\n💰 CURRENT BALANCE: Rs. {balance}")
        print("-" * 40)

        bet = input("🎲 Enter your bet (Q to quit): ")

        if bet.lower() == "q":
            break

        if not bet.isdigit():
            print("❌ Please enter a valid number!")
            continue

        bet = int(bet)

        if bet < 1 or bet > balance:
            print("❌ Invalid bet amount!")
            continue

        print("\nChoose your symbol:")
        for number, symbol in enumerate(symbols.values(), start=1):
            print(f"  {number}. {symbol}")

        inp = input("\nYour selection (1-3): ")

        if not inp.isdigit() or int(inp) not in (1, 2, 3):
            print("❌ Invalid symbol selection!")
            continue

        inp_result = choice(int(inp))

        balance -= bet

        print("\n🎰 SPINNING...")
        result = spin_roll()

        print_roll(result)

        outcome = win_loss(result, inp_result)
        credit = balance_logic(outcome, bet)

        balance += credit

        print("\n" + "=" * 40)

        if outcome == "Jackpot":
            print("       🎉 JACKPOT! 🎉")
        elif outcome == "Win":
            print("       🏆 YOU WON! 🏆")
        else:
            print("       😢 BETTER LUCK NEXT TIME!")

        print(f"\nSelected Symbol : {inp_result}")
        print(f"Game Result     : {outcome}")
        print(f"Bet Amount      : Rs. {bet}")
        print(f"Payout          : Rs. {credit}")
        print(f"New Balance     : Rs. {balance}")

        print("=" * 40)

    print("\n" + "=" * 40)
    print("           GAME OVER")
    print(f"     FINAL BALANCE: Rs. {balance}")
    print("=" * 40)


main()
