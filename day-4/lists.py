import random

print("Choose an example to run:")
print("1. v1 Who Gonna Pay the Bill?")
print("2. v2 Who Gonna Pay the Bill?\n")

switch = int(input("Enter your choice: "))
friends = ["John", "Paul", "George", "Ringo"]


def print_exercise_type(exerciseType):
    print("Who Gonna Pay the Bill?")
    print("-----------------------")
    print("Welcome to the Who Gonna Pay the Bill? with {exerciseType} \n ")


if switch != 1 and switch != 2:
    print("Invalid choice. Please try again.")
    exit(1)

if switch == 1:
    print_exercise_type("random.choice()")
    who_pays = random.choice(friends)
    print(f"{who_pays} is going to pay the bill today!")
elif switch == 2:
    print_exercise_type("random.randint()")
    who_pays = friends[random.randint(0, len(friends) - 1)]
    print(f"{who_pays} is going to pay the bill today!")
