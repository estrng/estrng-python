def format_name(f_name: str, l_name: str) -> str:
    return f"{f_name.title()} {l_name.title()}"


# print(format_name("john", "doe"))


# Function to function
def group_names(first_name: str, last_name: str) -> str:
    return first_name + " " + last_name


def capitalize_name(name: str) -> str:
    return name.title()


print(capitalize_name(group_names("john", "doe")))
