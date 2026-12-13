from models.player import Player
from services import validation

players = []
next_id = 1

def jersey_used(number):
    return any(p.jersey_number == number for p in players)

def add_player(name, birth_year, position, jersey_number,
               salary, previous_club):
    global next_id

    if not validation.valid_name(name):
        return None
    if not validation.valid_birth_year(birth_year):
        return None
    if not validation.valid_position(position):
        return None
    if not validation.valid_jersey_number(jersey_number):
        return None
    if jersey_used(jersey_number):
        return None
    if not validation.valid_salary(salary):
        return None
    if not validation.valid_previous_club(previous_club):
        return None

    player = Player(next_id, name, birth_year, position,
                    jersey_number, salary, previous_club)
    players.append(player)
    next_id += 1
    return player

def find_player_by_id(player_id):
    for player in players:
        if player.player_id == player_id:
            return player
    return None


def remove_player(player_id):
    player = find_player_by_id(player_id)
    if player is None:
        return False
    players.remove(player)
    return True

def find_player_by_name(name):
    for player in players:
        if player.name.lower() == name.lower():
            return player
    return None

def filter_by_salary(low:int, high:int):
    if not validation.valid_salary_range(low, high):
        return None
    matches = []
    for player in players:
        if low <= player.salary <= high:
            matches.append(player)

    return matches

def edit_player(player, field, value):
    if player is None:
        return False
    if field == "name":
        if not validation.valid_name(value):
            return False
    elif field == "birth_year":
        if not validation.valid_birth_year(value):
            return False
    elif field == "position":
        if not validation.valid_position(value):
            return False
    elif field == "jersey_number":
        if not validation.valid_jersey_number(value):
            return False
        if value != player.jersey_number and jersey_used(value):
            return False
    elif field == "salary":
        if not validation.valid_salary(value):
            return False
    elif field == "previous_club":
        if not validation.valid_previous_club(value):
            return False
    else:
        return False

    setattr(player, field, value)
    return True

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

