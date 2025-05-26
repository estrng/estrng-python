def print2(value: str, obj) -> None:
    print(f"Ex {value}")
    print(obj)
    print("\n")


capitals = {
    "France": "Paris",
    "Germany": "Berlin",
    "Italy": "Rome",
    "Spain": "Madrid",
    "Portugal": "Lisbon",
    "United Kingdom": "London",
}

# Nested dictionary

travel_info = {
    "France": ["Paris", "Nice", "Lyon"],
    "Germany": ["Berlin", "Munich", "Hamburg"],
    "Italy": ["Rome", "Venice", "Florence"],
    "Spain": ["Madrid", "Barcelona", "Seville"],
    "Portugal": ["Lisbon", "Porto", "Faro"],
    "United Kingdom": ["London", "Edinburgh", "Manchester"],
}

""" print2("Capitals", travel_info["France"][1])  # Output: Nice
 """

# Nested list

nested_list = ["Alice", ["Bob", "Charlie"], ["David", ["Eve", "Frank"]]]
""" print2("Show Alice", nested_list[0])  # Output: Alice
print2("Show Bob", nested_list[1][0])  # Output: Bob
print2("Show Eve", nested_list[2][1][0])  # Output: Eve """


# Complex nested structure

complex_travel_info = (
    {
        "France": {
            "capital": "Paris",
            "cities_visited": ["Nice", "Lyon"],
            "total_visits": 3,
        },
        "Germany": {
            "capital": "Berlin",
            "cities_visited": ["Munich", "Hamburg"],
            "total_visits": 1,
        },
        "Japan": {
            "capital": "Tokyo",
            "cities_visited": ["Kyoto", "Osaka"],
            "total_visits": 0,
        },
        "India": {
            "capital": "New Delhi",
            "cities_visited": ["Mumbai", "Bangalore"],
            "total_visits": 0,
        },
    },
)


""" print2(
    "Complex Travel Info", complex_travel_info[0]["France"]["cities_visited"][0]
)   """  # Output: Nice
