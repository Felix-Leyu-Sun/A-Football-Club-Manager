from Class import Player

players = []
next_id = 1


def jersey_used(number, except_player_id=None):
    """Return True if another player already uses this jersey number."""
    for player in players:
        if player.jersey_number == number and player.player_id != except_player_id:
            return True
    return False


def add_player(name, birth_year, position, jersey_number, salary, previous_club):
    global next_id
    if not isinstance(name, str) or not name.strip():
        return None
    if jersey_used(jersey_number):
        return None
    player = Player(next_id, name.strip(), birth_year, position,
                    jersey_number, salary, previous_club.strip())
    players.append(player)
    next_id += 1
    return player

def find_player(player_id):
    for player in players:
        if player.player_id == player_id:
            return player
    return None


def remove_player(player_id):
    player = find_player(player_id)
    if player is None:
        return False
    players.remove(player)
    return True


def update_player(player_id, name=None, birth_year=None, position=None,
                  jersey_number=None, salary=None, previous_club=None):
    player = find_player(player_id)
    if player is None:
        return False, "Player not found."
    # Check every requested change first, so a rejected edit changes nothing.
    if name is not None and (not isinstance(name, str) or not name.strip()):
        return False, "Name cannot be blank."
    if jersey_number is not None and jersey_used(jersey_number, except_player_id=player_id):
        return False, "That jersey number is already in use."

    if name is not None:
        player.name = name.strip()
    if birth_year is not None:
        player.birth_year = birth_year
    if position is not None:
        player.position = position
    if jersey_number is not None:
        player.jersey_number = jersey_number
    if salary is not None:
        player.salary = salary
    if previous_club is not None:
        player.previous_club = previous_club.strip()
    return True, "Player updated."

def update_salary(player_id, new_salary):
    return update_player(player_id, salary=new_salary)[0]


def update_previous_club(player_id, previous_club):
    return update_player(player_id, previous_club=previous_club)[0]


def search_players(keyword):
    keyword = keyword.strip().casefold()
    if not keyword:
        return []
    matches = []
    for player in players:
        if (keyword in player.name.casefold()
                or keyword in player.previous_club.casefold()):
            matches.append(player)
    return matches


