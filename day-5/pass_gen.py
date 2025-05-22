import random
import os
import pass_gen_char

print("Choose an example to run:")
print("1 - Easy Password Generator")
print("2 - Hard Password Generator")
print("3 - Very Hard Password Generator\n")
choice = input("Enter your choice: ")


amount_letters = 0
amount_numbers = 0
amount_symbols = 0
pass_size = 0
password = ""


def get_random_letters() -> str:
    return random.choice(pass_gen_char.letters)


def get_random_numbers() -> str:
    return random.choice(pass_gen_char.numbers)


def get_random_symbols(hard=False) -> str:
    if hard:
        return random.choice(pass_gen_char.hard_symbols)
    else:
        return random.choice(pass_gen_char.symbols)


def get_pass_config() -> str:
    global pass_size, amount_letters, amount_numbers, amount_symbols
    os.system("clear")
    pass_size = int(input("How many characters would you like in your password? "))
    amount_letters = (
        int(input("How many letters would you like in your password? ")) or 0
    )
    print("Left to complete: ", pass_size - amount_letters)
    amount_numbers = (
        int(input("How many numbers would you like in your password? ")) or 0
    )
    print("Left to complete: ", pass_size - amount_letters - amount_numbers)
    amount_symbols = (
        int(input("How many symbols would you like in your password? ")) or 0
    )
    print(
        "Left to complete: ",
        pass_size - amount_letters - amount_numbers - amount_symbols,
    )


def validate_amount_config():
    amount_sum = amount_letters + amount_numbers + amount_symbols

    if amount_sum < pass_size or amount_sum > pass_size:
        print("Invalid amount of characters. Please try again.")
        exit(1)


def show_password():
    global password
    os.system("clear")
    print(f"{password}")


if choice == "1":
    get_pass_config()
    validate_amount_config()
    for _ in range(amount_letters):
        password += get_random_letters()
    for _ in range(amount_numbers):
        password += get_random_numbers()
    for _ in range(amount_symbols):
        password += get_random_symbols()
    show_password()
elif choice == "2":
    get_pass_config()
    validate_amount_config()
    for _ in range(amount_letters):
        password += get_random_letters()
    for _ in range(amount_numbers):
        password += get_random_numbers()
    for _ in range(amount_symbols):
        password += get_random_symbols(True)
    show_password()
elif choice == "3":
    get_pass_config()
    validate_amount_config()

    for _ in range(pass_size):
        max_letters = 0
        max_numbers = 0
        max_symbols = 0
        if amount_letters > 0:
            max_letters = 1
            amount_letters -= 1
        if amount_numbers > 0:
            max_numbers = 1
            amount_numbers -= 1
        if amount_symbols > 0:
            max_symbols = 1
            amount_symbols -= 1
        if max_letters == 1:
            password += get_random_letters()
        if max_numbers == 1:
            password += get_random_numbers()
        if max_symbols == 1:
            password += get_random_symbols(True)

    show_password()
else:
    print("Invalid choice. Please try again.")
    exit(1)
