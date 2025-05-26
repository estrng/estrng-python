def print_the_example(name: str, actualExample) -> None:
    print(f"This is an example of {name}.")
    print(actualExample)
    print("\n")


this_is_a_dictionary_example = {"key1": "value1", "key2": "value2", "key3": "value3"}

dictionary = {"name": "John", "age": 30, "city": "New York"}

print_the_example("Dictionary", dictionary["name"])  # Output: John

# To add a new key-value pair

dictionary["job"] = "Engineer"
print(
    dictionary
)  # Output: {'name': 'John', 'age': 30, 'city': 'New York', 'job': 'Engineer'}

# Create a dictionary
my_new_dict = {}


# To Wipe the dictionary
my_new_dict.clear()
# or
my_new_dict = {}

# Update a value in the dictionary
dictionary["age"] = 31
print_the_example(
    "Updated Dictionary", dictionary
)  # Output: {'name': 'John', 'age': 31, 'city': 'New York', 'job': 'Engineer'}


# Loop through a dictionary
for key in dictionary:
    print_the_example("Loop through a dictionary", f"{key}: {dictionary[key]}")
    # to get the value only you can use retrieval mode:
    print_the_example(
        "Loop through a dictionary by Retrieval", dictionary[key]
    )  # Output: John, 31, New York, Engineer
