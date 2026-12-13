from enum import Enum

class Position(Enum):
    GK = "GK"
    DF = "DF"
    MF = "MF"
    FW = "FW"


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
        