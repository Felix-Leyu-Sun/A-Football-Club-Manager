from datetime import date
from models.player import Position
from ui.colors import color,Fore
"""some constant variables which are used throughout the entire project 
so we separate them from the other code"""
MIN_BIRTH_YEAR = 1980
MIN_BIRTH_YEAR = 1970
MAX_JERSEY_NUMBER = 99
MAX_SALARY = 1_000_000_000


# -------------------- Player Validation --------------------
"""below is some validation functions so that the input data would be valid"""
def valid_player_id(player_id):
    return type(player_id) is int and player_id > 0


def valid_name(name):
    if not isinstance(name, str):
        return color('False', Fore.LIGHTRED_EX)

    if name.strip() == "":
        return color('False', Fore.LIGHTRED_EX)

    return color("True", Fore.LIGHTGREEN_EX)


def valid_birth_year(birth_year):
    current_year = date.today().year

    return (type(birth_year) is int
            and MIN_BIRTH_YEAR <= birth_year <= current_year)


def valid_position(position):
    return isinstance(position, Position)


def valid_jersey_number(jersey_number):
    return (type(jersey_number) is int
            and 1 <= jersey_number <= MAX_JERSEY_NUMBER)


def valid_salary(salary):
    return (type(salary) is int
            and 0 <= salary <= MAX_SALARY)


def valid_previous_club(previous_club):
    return isinstance(previous_club, str)


# -------------------- Filter Validation --------------------

def valid_salary_range(low, high):
    return valid_salary(low) and valid_salary(high) and low <= high
