import random
import my_module

print("Choose an example to run:")
print("1. Megacena Numbers Generator")
print("2. Heads pr Tails")

switch = int(input("Enter your choice: "))

if switch == 1:
    print("Megacena Lottery Numbers Generator")
    print("-----------------------------------")
    print("Welcome to the Megacena Lottery Numbers Generator!")

    # Get the user's lucky number
    lucky_number = my_module.my_lucky_number
    print(f"Your lucky number is: {lucky_number}\n")

    # Generate 6 random numbers with my lucky number
    print("\nGenerating lottery numbers...")
    lottery_numbers = []
    for i in range(5):
        number = random.randint(1, 60)
        lottery_numbers.append(number)
    lottery_numbers.append(lucky_number)

    print("\nYour lottery numbers are:")
    print("-------------------------")
    print(sorted(lottery_numbers))

elif switch == 2:
    print("Heads or Tails")
    print("---------------")
    print("Welcome to the Heads or Tails game!")
    print("Let's flip a coin...")

    # Generate a random number
    coin = random.randint(0, 1)

    # Check if the number is 0 or 1
    if coin == 0:
        print("\nThe coin landed on Heads!")
    else:
        print("\nThe coin landed on Tails!")
