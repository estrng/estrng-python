big_number = 100
print(type(big_number))  # <class 'int'>

float_number = 0.1
print(type(float_number))  # <class 'float'>

better_big_number = 100_000_000
print(better_big_number)  # 100000000

string = "Hello, World!"
print(type(string))  # <class 'str'>
print("Hello, World!"[0])  # H

boolean = True
print(type(boolean))  # <class 'bool'>


# Casting
print(int(0.1))  # 0
print(float(100))  # 100.0
print(str(100))  # "100"
print(bool(0))  # False
print(bool(1))  # True
print(bool(100))  # True
print(bool(-100))  # True
print(bool(""))  # False
print(bool("Hello, World!"))  # True


# Challenge
name_of_the_user = input("What is your name? ")
length_of_the_name = len(name_of_the_user)

print("The length of your name is: " + str(length_of_the_name))
