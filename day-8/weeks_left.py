def life_in_weeks(age: int) -> str:
    weeks_left = (90 - age) * 52
    return f"You have {weeks_left} weeks left."


print(life_in_weeks(32))
