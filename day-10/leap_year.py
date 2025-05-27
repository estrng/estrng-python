def is_leap_year(year: int) -> bool:
    """
    Determine if a given year is a leap year.

    A year is a leap year if:
    - It is divisible by 4;
    - If it is divisible by 100, it must also be divisible by 400.

    :param year: The year to check.
    :return: True if the year is a leap year, False otherwise.
    """
    # return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
    test_1 = year % 4 == 0
    test_2 = year % 100 != 0
    test_3 = year % 400 == 0

    if test_1 and (test_2 or test_3):
        return True
    else:
        return False


print(is_leap_year(2025))
