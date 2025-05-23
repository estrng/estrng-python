# tip: the "name" is the parameter of the function
# tip: And the "Alice" and "Bob" are the arguments of the function


def greet(name: str = "") -> None:
    if name:
        print(f"Hello, {name}!")
    else:
        print("Hello, World!")
    print("Welcome to the Python programming world!")
    print("Let's learn and grow together.")


# greet()
# greet("Alice")
# greet("Bob")


def greet_with(name: str, location: str) -> None:
    print(f"Hello, {name}!")
    print(f"How's the weather in {location}!")


# greet_with("Alice", "New York")
# greet_with("Bob", "Los Angeles")
greet_with(name="Alice", location="New York")
greet_with(location="Los Angeles", name="Bob")
