import random

print("🎰 Welcome to the HAKARI Slot Machine 🎰")
print("Maximum amount you can add: 10,000")

# --- Add balance ---
while True:
    try:
        balance = float(input("Enter the amount you want to add: "))
        if 1 < balance <= 10000:
            print("✅ Amount added successfully!")
            break
        else:
            print("❌ Enter an amount between 1 and 10,000")
    except ValueError:
        print("❌ Please enter a valid number")

# --- Game loop ---
while True:
    print("\n===== MENU =====")
    print("1. Play Game")
    print("2. Check Balance")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        try:
            bet = float(input("Enter your bet amount: "))

            if bet <= 0:
                print("❌ Bet must be greater than zero")
                continue

            if bet > balance:
                print("❌ Insufficient balance")
                continue

            a = random.randint(1, 5)
            b = random.randint(1, 5)
            c = random.randint(1, 5)

            print(f"🎲 Results: {a} {b} {c}")

            if a == b == c:
                win = bet * 10
                balance += win
                print(f"🔥 JACKPOT! You won {win}")
            elif a == b or b == c or a == c:
                win = bet * 5
                balance += win
                print(f"✨ Nice! You won {win}")
            else:
                balance -= bet
                print("😢 You lost this round")

        except ValueError:
            print("❌ Invalid bet amount")

    elif choice == "2":
        print(f"💰 Current Balance: {balance}")

    elif choice == "3":
        print("👋 Thanks for playing!")
        break

    else:
        print("❌ Invalid option. Try again.")
