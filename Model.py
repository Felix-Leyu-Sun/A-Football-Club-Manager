from Class import Player

players = []
next_id = 1

def jersey_used(number):
    return any(p.jersey_number == number for p in players)

def add_player(name, birth_year, position,jersey_number, salary, previous_club):
    global next_id
    player = Player(next_id, name, birth_year, position,
                    jersey_number,salary,previous_club)
    players.append(player)
    next_id += 1
    return player
