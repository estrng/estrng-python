import random
import os

numbers = list(range(1000))
sorted_numbers = sorted(numbers)
percentage_of_runing_total = 30
list_of_that_percentage = []

for percent_count in sorted_numbers:
    if percentage_of_runing_total < 0:
        break
    else:
        random_index = random.randint(0, len(sorted_numbers) - 1)
        list_of_that_percentage.append(sorted_numbers[random_index])
        sorted_numbers.pop(random_index)
        percentage_of_runing_total -= 1


print("That is the list that you'll work with: ", list_of_that_percentage)

print("Choose an example to run:")
print("1. Sum of the list")
print("2. Max number of the list")
print("3. Max number of the list v2")
print("4. The Gauss Challenge")
print("5. Fizz Buzz Game\n")

choice = input("Enter your choice: ")

if choice == "1":
    print("Sum of the list: ", sum(list_of_that_percentage))
elif choice == "2":
    print("Max number of the list: ", max(list_of_that_percentage))
elif choice == "3":
    max_number = 0
    for number in list_of_that_percentage:
        if number > max_number:
            max_number = number
    print(
        f"Max number of the list v2 using for is: {max_number}",
    )
elif choice == "4":
    for number in range(1, 101):
        sum_of_numbers = number * (number + 1) / 2

    os.system("clear")
    print(f"Sum of the Gauss numbers: {sum_of_numbers}")
elif choice == "5":
    fizz_quantity = 0
    buzz_quantity = 0
    fizzbuzz_quantity = 0
    for number in range(1, 101):
        if number % 3 == 0 and number % 5 == 0:
            print("FizzBuzz")
            fizzbuzz_quantity += 1
        elif number % 3 == 0:
            print("Fizz")
            fizz_quantity += 1
        elif number % 5 == 0:
            print("Buzz")
            buzz_quantity += 1
        else:
            print(number)
    print("\nThis is the amount of Fizz, Buzz and Buzzfizz!")
    print(f"Fizz: {fizz_quantity}")
    print(f"Buzz: {buzz_quantity}")
    print(f"FizzBuzz: {fizzbuzz_quantity}")
else:
    print("Invalid choice. Please try again.")
    exit(1)
