from models.player import Player
from services import validation
from ui.colors import color
from ui.colors import Fore
players = []
next_id = 1

def jersey_used(number):
    return any(p.jersey_number == number for p in players)

def add_player(name, birth_year, position, jersey_number,
               salary, previous_club):
    global next_id

    if not validation.valid_name(name):
        return color('None', Fore.LIGHTRED_EX)
    if not validation.valid_birth_year(birth_year):
        return color('None', Fore.LIGHTRED_EX)
    if not validation.valid_position(position):
        return color('None', Fore.LIGHTRED_EX)
    if not validation.valid_jersey_number(jersey_number):
        return color('None', Fore.LIGHTRED_EX)
    if jersey_used(jersey_number):
        return color('None', Fore.LIGHTRED_EX)
    if not validation.valid_salary(salary):
        return color('None', Fore.LIGHTRED_EX)
    if not validation.valid_previous_club(previous_club):
        return color('None', Fore.LIGHTRED_EX)

    player = Player(next_id, name, birth_year, position,
                    jersey_number, salary, previous_club)
    players.append(player)
    next_id += 1
    return player

def find_player_by_id(player_id):
    for player in players:
        if player.player_id == player_id:
            return player
    return color('None', Fore.LIGHTRED_EX)


def remove_player(player_id):
    player = find_player_by_id(player_id)
    if player is None:
        return color('False', Fore.LIGHTRED_EX)
    players.remove(player)
    return color('True', Fore.LIGHTGREEN_EX)

def find_player_by_name(name):
    for player in players:
        if player.name.lower() == name.lower():
            return player
    return color('None', Fore.LIGHTRED_EX)

def filter_by_salary(low:int, high:int):
    if not validation.valid_salary_range(low, high):
        return color('None', Fore.LIGHTRED_EX)
    matches = []
    for player in players:
        if low <= player.salary <= high:
            matches.append(player)

    return matches

def edit_player(player, field, value):
    if player is None:
        return color('False', Fore.LIGHTRED_EX)
    if field == "name":
        if not validation.valid_name(value):
            return color('False', Fore.LIGHTRED_EX)
    elif field == "birth_year":
        if not validation.valid_birth_year(value):
            return color('False', Fore.LIGHTRED_EX)
    elif field == "position":
        if not validation.valid_position(value):
            return color('False', Fore.LIGHTRED_EX)
    elif field == "jersey_number":
        if not validation.valid_jersey_number(value):
            return color('False', Fore.LIGHTRED_EX)
        if value != player.jersey_number and jersey_used(value):
            return color('False', Fore.LIGHTRED_EX)
    elif field == "salary":
        if not validation.valid_salary(value):
            return color('False', Fore.LIGHTRED_EX)
    elif field == "previous_club":
        if not validation.valid_previous_club(value):
            return color('False', Fore.LIGHTRED_EX)
    else:
        return color('False', Fore.LIGHTRED_EX)

    setattr(player, field, value)
    return color('True', Fore.LIGHTGREEN_EX)

def get_sorted_players(choice, ascending=True):
    if choice == 1:
        result = []
        for position in ["GK", "DF", "MF", "FW"]:
            for player in players:
                if player.position.value == position:
                    result.append(player)
        return result

    result = list(players)

    for i in range(len(result)):
        for j in range(len(result) - 1 - i):
            left = result[j]
            right = result[j + 1]

            if choice == 2:
                should_swap = left.birth_year < right.birth_year
            elif ascending:
                should_swap = left.salary > right.salary
            else:
                should_swap = left.salary < right.salary

            if should_swap:
                result[j], result[j + 1] = result[j + 1], result[j]

    return result

