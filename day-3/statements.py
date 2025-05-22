print("Choose an example to run:")
print("1. If statement")
print("2. If-else statement")
print("3. If-elif-else statement")
print("4. BMI Calculator")
print("5. Pizza Order\n")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("\nRunning if statement example...")
    print("--------------------------------")
    # If statement
    print("Example 1: If statement")
    print("------------------------")
    number = int(input("Enter a number: "))
    if number > 0:
        print(f"{number} is a positive number.")
    print("--------------------------------")

elif choice == 2:
    print("\nRunning if-else statement example...")
    print("--------------------------------")
    # If-else statement
    print("Example 2: If-else statement")
    print("-----------------------------")
    number = int(input("Enter a number: "))
    if number > 0:
        print(f"{number} is a positive number.")
    else:
        print(f"{number} is a negative number.")
    print("--------------------------------")

elif choice == 3:
    print("\nRunning if-elif-else statement example...")
    print("--------------------------------")
    # If-elif-else statement
    print("Example 3: If-elif-else statement")
    print("---------------------------------")
    number = int(input("Enter a number: "))
    if number > 0:
        print(f"{number} is a positive number.")
    elif number < 0:
        print(f"{number} is a negative number.")
    else:
        print(f"{number} is zero.")
    print("--------------------------------")

elif choice == 4:
    print("\nRunning BMI Calculator example...")
    print("--------------------------------")
    # BMI Calculator
    print("Example 4: BMI Calculator")
    print("--------------------------")
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in cetimeters: "))
    bmi = weight / (height**2) * 10000
    print(f"Your BMI is: {bmi:.2f}")
    if bmi < 18.5:
        print("You are underweight.")
    elif 18.5 <= bmi < 25:
        print("You are normal weight.")
    elif 25 <= bmi < 30:
        print("You are overweight.")
    else:
        print("You are obese")

elif choice == 5:
    exercise_version = input(
        "Which version of the Pizza Order do you want to run? (1/2): \n"
    )

    if exercise_version == "1":
        print("Welcome to the Pizza Order!\n")
        size = input("What size pizza do you want? S, M, or L: ")
        pepperoni = input("Do you want pepperoni? Y or N: ")
        extra_cheese = input("Do you want extra cheese? Y or N: ")
        print("\nCalculating your bill...\n")

        bill = 0
        small_pizza = 15
        medium_pizza = 20
        large_pizza = 25
        pepperoni_small = 2
        pepperoni_medium_large = 3
        extra_cheese = 1

        if size == "S":
            bill += small_pizza
            if pepperoni == "Y":
                bill += pepperoni_small
            if extra_cheese == "Y":
                bill += extra_cheese
        elif size == "M":
            bill += medium_pizza
            if pepperoni == "Y":
                bill += pepperoni_medium_large
            if extra_cheese == "Y":
                bill += extra_cheese
        elif size == "L":
            bill += large_pizza
            if pepperoni == "Y":
                bill += pepperoni_medium_large
            if extra_cheese == "Y":
                bill += extra_cheese
        else:
            print("Invalid size. Please try again.")

        print(f"Your final bill is: ${bill}")
    elif exercise_version == "2":
        print("Welcome to the Pizza Order!\n")
        size = input("What size pizza do you want? S, M, or L: ")
        pepperoni = input("Do you want pepperoni? Y or N: ")
        extra_cheese = input("Do you want extra cheese? Y or N: ")
        print("\nCalculating your bill...\n")

        prices = {
            "S": 15,
            "M": 20,
            "L": 25,
            "pepperoni_small": 2,
            "pepperoni_medium_large": 3,
            "extra_cheese": 1,
        }

        def calculate_bill(size, pepperoni, extra_cheese):
            bill = prices[size]
            if pepperoni == "Y":
                bill += (
                    prices["pepperoni_small"]
                    if size == "S"
                    else prices["pepperoni_medium_large"]
                )
            if extra_cheese == "Y":
                bill += prices["extra_cheese"]
            return bill

        if size in prices:
            bill = calculate_bill(size, pepperoni, extra_cheese)
            print(f"Your final bill is: ${bill}")
        else:
            print("Invalid size. Please try again.")
