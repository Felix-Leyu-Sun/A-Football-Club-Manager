import json
from enum import Enum

class Position(Enum):
    GK = 'GK'
    DF = 'DF'
    MF = 'MF'
    FW = 'FW'

class Player:
    def __init__(self,player_id:int,name:str,birth_year:int,
                 position:Position,jersey_number:int,salary:int,previous_club:str):
        self.player_id = player_id
        self.name = name
        self.birth_year = birth_year
        self.position = position
        self.jersey_number = jersey_number
        self.salary = salary
        self.previous_club = previous_club

fileName = 'player.json'

def turn_player_into_dictionary(player):
    return {
        'player_id':player.player_id,
        'name':player.name,
        'birth_year':player.birth_year,
        'position':player.position,
        'jersey_number':player.jersey_number,
        'salary':player.salary,
        'previous_club':player.previous_club,
    }

def dictionary_to_player(data):
    return Player(
        data['player_id'],
        data['name'],
        data['birth_year'],
        Position(data['position']),
        data['jersey_number'],
        data['salary'],
        data['previous_club'],
    )

records = []

def save_player(players,filename=fileName):

    for player in players:
        records.append(turn_player_into_dictionary(player))
    try:
        with open(filename,'w',encoding='utf-8') as f:
            json.dump(records,f,ensure_ascii=False,indent=2)
            return True
    except OSError:
        return False

def load_players(filename=fileName):
    try:
        with open(filename,'r',encoding='utf-8') as f:
            records = json.laod(f)
    except FileNotFoundError:
        return []
    players = []
    for data in records:
        try:
            players.append(turn_player_into_dictionary(data))
        except (KeyError, ValueError, TypeError):
            continue
        return players

