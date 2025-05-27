from operations import add, subtract, divide, multiply, percentage
from os import system


def run_challange_version():
    print("Welcome to the calculator challanger! Choose the version to run: ")
    print("")
    print("1 - V1")
    print("2 - V2")
    print("3 - Porcentage")
    print("")
    version = input("Choosed one here: ")

    match version:
        case "1":
            calculator_v1()
        case "2":
            calculator_v2()
        case "3":
            porcentage()
        case _:
            print("Invalid version")


def message(n1: float, operation: str, n2: float, value: float) -> None:
    return print(f"{n1} {operation} {n2} = {value}")


def calculator_v1():
    system("clear")
    running = "y"
    n1 = float(input("Enter first number: "))

    while running == "y":
        n2 = 0
        result = 0

        operation = input("Chosse the operation: + - / * \n")

        n2 = float(input("Enter second number: "))

        if operation == "+":
            result = add(n1, n2)
            message(n1, operation, n2, result)
            running = input("Do you want to continue (y/n): ")
            n1 = result
        elif operation == "-":
            result = subtract(n1, n2)
            message(n1, operation, n2, result)
            running = input("Do you want to continue (y/n): ")
            n1 = result
        elif operation == "/":
            result = divide(n1, n2)
            message(n1, operation, n2, result)
            running = input("Do you want to continue (y/n): ")
            n1 = result
        elif operation == "*":
            result = multiply(n1, n2)
            message(n1, operation, n2, result)
            running = input("Do you want to continue (y/n): ")
            n1 = result
        else:
            print("to be implemented")
            running = False


def calculator_v2():
    system("clear")
    operations = {"+": add, "-": subtract, "/": divide, "*": multiply}
    running = "y"
    n1 = float(input("Enter first number: "))

    while running == "y":
        n2 = 0
        result = 0

        operation = input("Chosse the operation: + - / * \n")

        n2 = float(input("Enter second number: "))

        result = operations[operation](n1, n2)
        message(n1, operation, n2, result)
        running = input("Do you want to continue (y/n): ")
        if running == "y":
            n1 = result


def porcentage():
    system("clear")
    run = "y"

    while run == "y":
        part = float(input("The percentage PART wanted (%): "))
        whole = float(input("The aiming WHOLE: "))
        print(f"So {part}% of {whole} is: {percentage(part, whole)}")
        run = input("Do you want to continue (y/n): ")


run_challange_version()
