from random import randint, choice
from colorama import init, Fore, Back, Style
import sys
import os
import configparser

init(autoreset=True)

class Casino:
    def __init__(self, config, symbols, pay):
        self.config = config
        self.symbols = symbols
        self.pay = pay

        self.balance = config.getint('Stats', 'balance')
        self.twists = config.getint('Stats', 'twists')
        self.jackpots = config.getint('Stats', 'jackpots')
        
    def save(self):
        self.config['Stats']['balance'] = str(self.balance)
        self.config['Stats']['twists'] = str(self.twists)
        self.config['Stats']['jackpots'] = str(self.jackpots)

        with open('config.ini', 'w') as f:
            self.config.write(f)

    def menu(self):
        print("====== Casino Menu ======")
        print(Fore.GREEN + f"💰Balance: {self.balance}💰")
        print(Fore.RED + f"Twists: {self.twists}")
        print(Fore.YELLOW + f"💎Jackpots: {self.jackpots}💎\n")

        print("1.", Fore.GREEN + "Play slots")
        print("2.", Fore.YELLOW + "Pay for jackpots")
        print("3.", Fore.RED + "Exit\n")

        choice = int(input("Enter the choice: "))
        os.system('cls' if os.name == 'nt' else 'clear')

        if choice == 1:
            self.slots()
            os.system('cls' if os.name == 'nt' else 'clear')
        elif choice == 2:
            print(self.pay)
            print()
            self.menu()
        elif choice == 3:
            self.save()
            sys.exit()
        else:
            print("Wrong choice")

    def slots(self):
        while True:
            print(Fore.GREEN + f"💰Balance: {self.balance}💰")
            bet = input("\nEnter the bet (or q for exit): ")
            os.system('cls' if os.name == 'nt' else 'clear')

            if bet.lower() == "q":
                self.save()
                os.system('cls' if os.name == 'nt' else 'clear')
                self.menu()

            if not bet.isdigit():
                print("❌ Enter the num!")
                continue

            bet = int(bet)

            if bet <= 0 or bet > self.balance:
                print("❌ Wrong bet")
                continue

            self.balance -= bet
            self.twists += 1

            win = self.spin(bet)
            self.balance += win

            self.save()

    def spin(self, bet):
        slots = [choice(self.symbols) for _ in range(3)]
        print()
        print("═════════════")
        print(" │ ".join(slots))
        print("═════════════")

        unique_slots = set(slots)

        if len(unique_slots) == 1:
            symbol = slots[0]
            self.jackpots += 1
            win = bet * self.pay[symbol]
            print(Fore.GREEN + f"🎉 JACKPOT! Win {win}")
            return win

        elif len(unique_slots) == 2:
            win = bet * 2
            print(Fore.YELLOW + f"🍒Small win {win}")
            return win


        print(Fore.RED + "No win")
        return 0

if __name__ == "__main__":
    config = configparser.ConfigParser()
    config.read("config.ini")

    symbols = ["🍒", "🔔", "🪙", "💰", "💎", "7"]
    pay = {
        "🍒": 3,
        "🔔": 5,
        "🪙": 10,
        "💰": 20,
        "💎": 50,
        "7": 100,
    }

    gambling = Casino(config, symbols, pay)
    gambling.menu()