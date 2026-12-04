from bdb import Breakpoint

from Class import Player,Position
import Model

def show_menu():
    """the main menu screen"""
    print("\n===Football Player Manager===")
    print("1. Add player")
    print("2. Remove player")
    print("3. View all players")
    print("4. Edit player")
    print("5. Search Player")
    print("6. Sort players")
    print("7. Filter by salary")
    print("0. Exit")

Model.players = []
positions = ["GK","DF","MF","FW"]

#-------------------------Some Tools----------------------------------
def get_int(prompt: str, low: int, high: int):
    """the template for getting an integer from the user"""
    while True:
        initial_data = input(prompt).strip()
        if initial_data == "":
            print("Please enter an integer.")
            continue
        try:
            value = int(initial_data)
        except ValueError:
            print("Please enter an integer.")
            continue
        if low <= value <= high:
            return value
        else:
            print(f"  Value must be between {low} and {high}.")

def get_text(prompt:str):
    """the template for getting a text from the user"""
    while True:
        initial_data = input(prompt).strip().title()
        if initial_data != "":
            return initial_data
        else:
            print("Enter shouldn't be blank.")
            continue

def print_table(players):
    """the template for printing a table"""
    if not players:
        print("\nNo players selected.")
        return
    header = (f"{'ID':<4}{'Name':<22}{'Born':<6}{'Pos':<5}{'No.':<5}"
              f"{'salary/year/£':^14}{"previous_club":^20}")
    print("\n" + header)
    print("-" * len(header))
    for p in players:
        print(f"{p.player_id:<4}{p.name:<22}{p.birth_year:<6}"
              f"{p.position.value:<5}{p.jersey_number:<5}"
              f"{p.salary:^14}{p.previous_club:^20}")
    print()

#-----------------------running code-------------------------
def add_player():
    while True:
        name = get_text("Name: ")
        if not name.strip().title():
            print("\nPlease enter a name.")
            continue
        if not isinstance(name.strip().title(), str):
            print("\nPlease enter a valid name.")
            continue
        name = name.strip().title()
        break
    birth_year = get_int("Birth Year: ",1970,2026)
    choice = get_int("Position 1)GK 2)DF 3)MF 4)FW: ",1,4)
    position = Position(positions[choice-1])
    while True:
        jersey_number = get_int("Jersey Number: ",1,99)
        if not Model.jersey_used(jersey_number):
            break
        print("That number is already in use.")
    salary = get_int("Salary/year: ",0,1000000000)
    club = input("Previous club (can be empty): ").strip().title()
    Model.add_player(name,birth_year,position,jersey_number,salary,club)
    print(f"Successfully added player {name.strip().title()}")



def remove_player():
    pass


def edit_player():
    if not Model.players:
        print("\nNo players selected.")
        return

    print_table(Model.players)
    player_id = get_int("\nPlayer ID(0 to cancel): ",0,100)
    if player_id==0:
        print("Cancelled.")
        return

    player=None
    for p in Model.players:
        if p.player_id == player_id:
            player=p
            break

    if player is None:
        print("Player{player_id} not found.")
        return

    while True:
        print_table([player])
        print("Edit:1)Name 2)Birth year 3)Position 4)Jersey Number 5)Salary 6)Previous club 0)Cancelled")
        choice = get_int("Choice:",0,6)
        if choice == 1:
            player.name = get_text("Name: ")
            print("Name updated.")
        elif choice == 2:
            player.birth_year = get_int("Birth Year: ",1970,2026)
            print("Birth year updated.")
        elif choice == 3:
            option = get_int("New position 1)GK 2)DF 3)MF 4)FW: ", 1, 4)
            player.position = Position(positions[option - 1])
            print("Position updated.")
        elif choice == 4:
            while True:
                jersey_number = get_int("New jersey Number: ", 1, 99)
                if jersey_number!=player.jersey_number and Model.jersey_used(jersey_number):
                    print("That number is already in use.")
                else:
                    player.jersey_number = jersey_number
                    print("Jersey number updated.")
                    break
        elif choice == 5:
            player.salary = get_int("Salary/year: ",0,1000000000)
            print("Salary updated.")
        elif choice == 6:
            player.previous_club = input("New previous club (can be empty): ").strip().title()
            print("Previous club updated.")
        elif choice == 0:
            print("Player updated.")
            return


def search_player():
    pass


def sort_players():
    choice = get_int("Sort by 1)position 2)birth year 3)salary: ", 1, 3)
    if choice == 1:
        result = []
        for position in positions:
            for p in Model.players:
                if p.position.value == position:
                    result.append(p)
        print_table(result)
        return result
    if choice == 2:
        result=list(Model.players)
        for i in range (len(result)):
            for j in range (len(result)-1-i):
                if result[j].birth_year < result[j+1].birth_year:
                    result[j], result[j+1] = result[j+1], result[j]
        print_table(result)
        return result
    else:
        result = list(Model.players)
        option = get_int("1)ascending 2)descending: ",1,2)
        if option == 1:
            for i in range(len(result)):
                for j in range(len(result) -1 -i):
                    if result[j].salary > result[j+1].salary:
                        result[j], result[j+1] = result[j+1], result[j]
            print_table(result)
            return result
        else:
            for i in range(len(result)):
                for j in range(len(result) -1 -i):
                    if result[j].salary < result[j+1].salary:
                        result[j], result[j+1] = result[j+1], result[j]
            print_table(result)
            return result

def get_int_of_filter(prompt:str,low_sf:int,high_sf:int):
    while True:
      filter_data1 = input(prompt).strip()
      if filter_data1 =='':
        print('The salary of the players should be an integer.So enter an integer,Please')
        continue
      try:
        value_sf = int(filter_data1)
      except ValueError:
        print('The salary of the player should be an integer.So enter an integer,Please')
        continue
      if low_sf <= value_sf <= high_sf:
        return value_sf
      else:
        print(f'   The salary of the players must be between {low_sf} and {high_sf} bro')



def filter_salary():
    low_sf = get_int_of_filter('The lower bound of the salary is :',0,1000000000)
    high_sf = get_int_of_filter('The upper bound of the salary is :',low_sf,1000000000)

    result_sf = []
    for x_sf in Model.players:
        if low_sf<=x_sf.salary<=high_sf:
            result_sf.append(x_sf)
    if not result_sf:
        print(f'\n No player owns the salary between {low_sf} and {high_sf}')
        return result_sf
    print(f'\n Player(s) who earn the salary between {low_sf} and {high_sf} are shown below')
    print_table(result_sf)
    return result_sf
#####The function and variety that have '_sf' tail are for the function of sorting players with the salary .So don't use it again.


def main():
    running = True
    while running:
        show_menu()
        choice = input("\nEnter your choice: ")
        if choice == "1":
            add_player()
        elif choice == "2":
            remove_player()
        elif choice == "3":
            print_table(Model.players)
        elif choice =="4":
            edit_player()
        elif choice =="5":
            search_player()
        elif choice =="6":
            sort_players()
        elif choice == "7":
            filter_salary()
        elif choice == "0":
            running = False
            print("\nGoodbye!")
        else:
            print("Please enter a valid option")

if __name__ == "__main__":
    main()


from bdb import Breakpoint

from Class import Player,Position
import Model

def show_menu():
    """the main menu screen"""
    print("\n===Football Player Manager===")
    print("1. Add player")
    print("2. Remove player")
    print("3. View all players")
    print("4. Edit player")
    print("5. Search Player")
    print("6. Sort players")
    print("7. Filter by salary")
    print("0. Exit")

Model.players = []
positions = ["GK","DF","MF","FW"]

#-------------------------Some Tools----------------------------------
def get_int(prompt: str, low: int, high: int):
    """the template for getting an integer from the user"""
    while True:
        initial_data = input(prompt).strip()
        if initial_data == "":
            print("Please enter an integer.")
            continue
        try:
            value = int(initial_data)
        except ValueError:
            print("Please enter an integer.")
            continue
        if low <= value <= high:
            return value
        else:
            print(f"  Value must be between {low} and {high}.")

def get_text(prompt:str):
    """the template for getting a text from the user"""
    while True:
        initial_data = input(prompt).strip().title()
        if initial_data != "":
            return initial_data
        else:
            print("Enter shouldn't be blank.")
            continue

def print_table(players):
    """the template for printing a table"""
    if not players:
        print("\nNo players selected.")
        return
    header = (f"{'ID':<4}{'Name':<22}{'Born':<6}{'Pos':<5}{'No.':<5}"
              f"{'salary/year/£':^14}{"previous_club":^20}")
    print("\n" + header)
    print("-" * len(header))
    for p in players:
        print(f"{p.player_id:<4}{p.name:<22}{p.birth_year:<6}"
              f"{p.position.value:<5}{p.jersey_number:<5}"
              f"{p.salary:^14}{p.previous_club:^20}")
    print()

#-----------------------running code-------------------------
def add_player():
    while True:
        name = get_text("Name: ")
        if not name.strip().title():
            print("\nPlease enter a name.")
            continue
        if not isinstance(name.strip().title(), str):
            print("\nPlease enter a valid name.")
            continue
        name = name.strip().title()
        break
    birth_year = get_int("Birth Year: ",1970,2026)
    choice = get_int("Position 1)GK 2)DF 3)MF 4)FW: ",1,4)
    position = Position(positions[choice-1])
    while True:
        jersey_number = get_int("Jersey Number: ",1,99)
        if not Model.jersey_used(jersey_number):
            break
        print("That number is already in use.")
    salary = get_int("Salary/year: ",0,1000000000)
    club = input("Previous club (can be empty): ").strip().title()
    Model.add_player(name,birth_year,position,jersey_number,salary,club)
    print(f"Successfully added player {name.strip().title()}")



def remove_player():
    pass


def edit_player():
    if not Model.players:
        print("\nNo players selected.")
        return

    print_table(Model.players)
    player_id = get_int("\nPlayer ID(0 to cancel): ",0,100)
    if player_id==0:
        print("Cancelled.")
        return

    player=None
    for p in Model.players:
        if p.player_id == player_id:
            player=p
            break

    if player is None:
        print("Player{player_id} not found.")
        return

    while True:
        print_table([player])
        print("Edit:1)Name 2)Birth year 3)Position 4)Jersey Number 5)Salary 6)Previous club 0)Cancelled")
        choice = get_int("Choice:",0,6)
        if choice == 1:
            player.name = get_text("Name: ")
            print("Name updated.")
        elif choice == 2:
            player.birth_year = get_int("Birth Year: ",1970,2026)
            print("Birth year updated.")
        elif choice == 3:
            option = get_int("New position 1)GK 2)DF 3)MF 4)FW: ", 1, 4)
            player.position = Position(positions[option - 1])
            print("Position updated.")
        elif choice == 4:
            while True:
                jersey_number = get_int("New jersey Number: ", 1, 99)
                if jersey_number!=player.jersey_number and Model.jersey_used(jersey_number):
                    print("That number is already in use.")
                else:
                    player.jersey_number = jersey_number
                    print("Jersey number updated.")
                    break
        elif choice == 5:
            player.salary = get_int("Salary/year: ",0,1000000000)
            print("Salary updated.")
        elif choice == 6:
            player.previous_club = input("New previous club (can be empty): ").strip().title()
            print("Previous club updated.")
        elif choice == 0:
            print("Player updated.")
            return


def search_player():
    pass


def sort_players():
    choice = get_int("Sort by 1)position 2)birth year 3)salary: ", 1, 3)
    if choice == 1:
        result = []
        for position in positions:
            for p in Model.players:
                if p.position.value == position:
                    result.append(p)
        print_table(result)
        return result
    if choice == 2:
        result=list(Model.players)
        for i in range (len(result)):
            for j in range (len(result)-1-i):
                if result[j].birth_year < result[j+1].birth_year:
                    result[j], result[j+1] = result[j+1], result[j]
        print_table(result)
        return result
    else:
        result = list(Model.players)
        option = get_int("1)ascending 2)descending: ",1,2)
        if option == 1:
            for i in range(len(result)):
                for j in range(len(result) -1 -i):
                    if result[j].salary > result[j+1].salary:
                        result[j], result[j+1] = result[j+1], result[j]
            print_table(result)
            return result
        else:
            for i in range(len(result)):
                for j in range(len(result) -1 -i):
                    if result[j].salary < result[j+1].salary:
                        result[j], result[j+1] = result[j+1], result[j]
            print_table(result)
            return result

def get_int_of_filter(prompt:str,low_sf:int,high_sf:int):
    while True:
      filter_data1 = input(prompt).strip()
      if filter_data1 =='':
        print('The salary of the players should be an integer.So enter an integer,Please')
        continue
      try:
        value_sf = int(filter_data1)
      except ValueError:
        print('The salary of the player should be an integer.So enter an integer,Please')
        continue
      if low_sf <= value_sf <= high_sf:
        return value_sf
      else:
        print(f'   The salary of the players must be between {low_sf} and {high_sf} bro')



def filter_salary():
    low_sf = get_int_of_filter('The lower bound of the salary is :',0,1000000000)
    high_sf = get_int_of_filter('The upper bound of the salary is :',low_sf,1000000000)

    result_sf = []
    for x_sf in Model.players:
        if low_sf<=x_sf.salary<=high_sf:
            result_sf.append(x_sf)
    if not result_sf:
        print(f'\n No player owns the salary between {low_sf} and {high_sf}')
        return result_sf
    print(f'\n Player(s) who earn the salary between {low_sf} and {high_sf} are shown below')
    print_table(result_sf)
    return result_sf
#####The function and variety that have '_sf' tail are for the function of sorting players with the salary .So don't use it again.


def main():
    running = True
    while running:
        show_menu()
        choice = input("\nEnter your choice: ")
        if choice == "1":
            add_player()
        elif choice == "2":
            remove_player()
        elif choice == "3":
            print_table(Model.players)
        elif choice =="4":
            edit_player()
        elif choice =="5":
            search_player()
        elif choice =="6":
            sort_players()
        elif choice == "7":
            filter_salary()
        elif choice == "0":
            running = False
            print("\nGoodbye!")
        else:
            print("Please enter a valid option")

if __name__ == "__main__":
    main()


from bdb import Breakpoint

from Class import Player,Position
import Model

def show_menu():
    """the main menu screen"""
    print("\n===Football Player Manager===")
    print("1. Add player")
    print("2. Remove player")
    print("3. View all players")
    print("4. Edit player")
    print("5. Search Player")
    print("6. Sort players")
    print("7. Filter by salary")
    print("0. Exit")

Model.players = []
positions = ["GK","DF","MF","FW"]

#-------------------------Some Tools----------------------------------
def get_int(prompt: str, low: int, high: int):
    """the template for getting an integer from the user"""
    while True:
        initial_data = input(prompt).strip()
        if initial_data == "":
            print("Please enter an integer.")
            continue
        try:
            value = int(initial_data)
        except ValueError:
            print("Please enter an integer.")
            continue
        if low <= value <= high:
            return value
        else:
            print(f"  Value must be between {low} and {high}.")

def get_text(prompt:str):
    """the template for getting a text from the user"""
    while True:
        initial_data = input(prompt).strip().title()
        if initial_data != "":
            return initial_data
        else:
            print("Enter shouldn't be blank.")
            continue

def print_table(players):
    """the template for printing a table"""
    if not players:
        print("\nNo players selected.")
        return
    header = (f"{'ID':<4}{'Name':<22}{'Born':<6}{'Pos':<5}{'No.':<5}"
              f"{'salary/year/£':^14}{"previous_club":^20}")
    print("\n" + header)
    print("-" * len(header))
    for p in players:
        print(f"{p.player_id:<4}{p.name:<22}{p.birth_year:<6}"
              f"{p.position.value:<5}{p.jersey_number:<5}"
              f"{p.salary:^14}{p.previous_club:^20}")
    print()

#-----------------------running code-------------------------
def add_player():
    while True:
        name = get_text("Name: ")
        if not name.strip().title():
            print("\nPlease enter a name.")
            continue
        if not isinstance(name.strip().title(), str):
            print("\nPlease enter a valid name.")
            continue
        name = name.strip().title()
        break
    birth_year = get_int("Birth Year: ",1970,2026)
    choice = get_int("Position 1)GK 2)DF 3)MF 4)FW: ",1,4)
    position = Position(positions[choice-1])
    while True:
        jersey_number = get_int("Jersey Number: ",1,99)
        if not Model.jersey_used(jersey_number):
            break
        print("That number is already in use.")
    salary = get_int("Salary/year: ",0,1000000000)
    club = input("Previous club (can be empty): ").strip().title()
    Model.add_player(name,birth_year,position,jersey_number,salary,club)
    print(f"Successfully added player {name.strip().title()}")



def remove_player():
    pass


def edit_player():
    if not Model.players:
        print("\nNo players selected.")
        return

    print_table(Model.players)
    player_id = get_int("\nPlayer ID(0 to cancel): ",0,100)
    if player_id==0:
        print("Cancelled.")
        return

    player=None
    for p in Model.players:
        if p.player_id == player_id:
            player=p
            break

    if player is None:
        print("Player{player_id} not found.")
        return

    while True:
        print_table([player])
        print("Edit:1)Name 2)Birth year 3)Position 4)Jersey Number 5)Salary 6)Previous club 0)Cancelled")
        choice = get_int("Choice:",0,6)
        if choice == 1:
            player.name = get_text("Name: ")
            print("Name updated.")
        elif choice == 2:
            player.birth_year = get_int("Birth Year: ",1970,2026)
            print("Birth year updated.")
        elif choice == 3:
            option = get_int("New position 1)GK 2)DF 3)MF 4)FW: ", 1, 4)
            player.position = Position(positions[option - 1])
            print("Position updated.")
        elif choice == 4:
            while True:
                jersey_number = get_int("New jersey Number: ", 1, 99)
                if jersey_number!=player.jersey_number and Model.jersey_used(jersey_number):
                    print("That number is already in use.")
                else:
                    player.jersey_number = jersey_number
                    print("Jersey number updated.")
                    break
        elif choice == 5:
            player.salary = get_int("Salary/year: ",0,1000000000)
            print("Salary updated.")
        elif choice == 6:
            player.previous_club = input("New previous club (can be empty): ").strip().title()
            print("Previous club updated.")
        elif choice == 0:
            print("Player updated.")
            return


def search_player():
    pass


def sort_players():
    choice = get_int("Sort by 1)position 2)birth year 3)salary: ", 1, 3)
    if choice == 1:
        result = []
        for position in positions:
            for p in Model.players:
                if p.position.value == position:
                    result.append(p)
        print_table(result)
        return result
    if choice == 2:
        result=list(Model.players)
        for i in range (len(result)):
            for j in range (len(result)-1-i):
                if result[j].birth_year < result[j+1].birth_year:
                    result[j], result[j+1] = result[j+1], result[j]
        print_table(result)
        return result
    else:
        result = list(Model.players)
        option = get_int("1)ascending 2)descending: ",1,2)
        if option == 1:
            for i in range(len(result)):
                for j in range(len(result) -1 -i):
                    if result[j].salary > result[j+1].salary:
                        result[j], result[j+1] = result[j+1], result[j]
            print_table(result)
            return result
        else:
            for i in range(len(result)):
                for j in range(len(result) -1 -i):
                    if result[j].salary < result[j+1].salary:
                        result[j], result[j+1] = result[j+1], result[j]
            print_table(result)
            return result

def get_int_of_filter(prompt:str,low_sf:int,high_sf:int):
    while True:
      filter_data1 = input(prompt).strip()
      if filter_data1 =='':
        print('The salary of the players should be an integer.So enter an integer,Please')
        continue
      try:
        value_sf = int(filter_data1)
      except ValueError:
        print('The salary of the player should be an integer.So enter an integer,Please')
        continue
      if low_sf <= value_sf <= high_sf:
        return value_sf
      else:
        print(f'   The salary of the players must be between {low_sf} and {high_sf} bro')



def filter_salary():
    low_sf = get_int_of_filter('The lower bound of the salary is :',0,1000000000)
    high_sf = get_int_of_filter('The upper bound of the salary is :',low_sf,1000000000)

    result_sf = []
    for x_sf in Model.players:
        if low_sf<=x_sf.salary<=high_sf:
            result_sf.append(x_sf)
    if not result_sf:
        print(f'\n No player owns the salary between {low_sf} and {high_sf}')
        return result_sf
    print(f'\n Player(s) who earn the salary between {low_sf} and {high_sf} are shown below')
    print_table(result_sf)
    return result_sf
#####The function and variety that have '_sf' tail are for the function of sorting players with the salary .So don't use it again.


def main():
    running = True
    while running:
        show_menu()
        choice = input("\nEnter your choice: ")
        if choice == "1":
            add_player()
        elif choice == "2":
            remove_player()
        elif choice == "3":
            print_table(Model.players)
        elif choice =="4":
            edit_player()
        elif choice =="5":
            search_player()
        elif choice =="6":
            sort_players()
        elif choice == "7":
            filter_salary()
        elif choice == "0":
            running = False
            print("\nGoodbye!")
        else:
            print("Please enter a valid option")

if __name__ == "__main__":
    main()


from bdb import Breakpoint

from Class import Player,Position
import Model

def show_menu():
    """the main menu screen"""
    print("\n===Football Player Manager===")
    print("1. Add player")
    print("2. Remove player")
    print("3. View all players")
    print("4. Edit player")
    print("5. Search Player")
    print("6. Sort players")
    print("7. Filter by salary")
    print("0. Exit")

Model.players = []
positions = ["GK","DF","MF","FW"]

#-------------------------Some Tools----------------------------------
def get_int(prompt: str, low: int, high: int):
    """the template for getting an integer from the user"""
    while True:
        initial_data = input(prompt).strip()
        if initial_data == "":
            print("Please enter an integer.")
            continue
        try:
            value = int(initial_data)
        except ValueError:
            print("Please enter an integer.")
            continue
        if low <= value <= high:
            return value
        else:
            print(f"  Value must be between {low} and {high}.")

def get_text(prompt:str):
    """the template for getting a text from the user"""
    while True:
        initial_data = input(prompt).strip().title()
        if initial_data != "":
            return initial_data
        else:
            print("Enter shouldn't be blank.")
            continue

def print_table(players):
    """the template for printing a table"""
    if not players:
        print("\nNo players selected.")
        return
    header = (f"{'ID':<4}{'Name':<22}{'Born':<6}{'Pos':<5}{'No.':<5}"
              f"{'salary/year/£':^14}{"previous_club":^20}")
    print("\n" + header)
    print("-" * len(header))
    for p in players:
        print(f"{p.player_id:<4}{p.name:<22}{p.birth_year:<6}"
              f"{p.position.value:<5}{p.jersey_number:<5}"
              f"{p.salary:^14}{p.previous_club:^20}")
    print()

#-----------------------running code-------------------------
def add_player():
    while True:
        name = get_text("Name: ")
        if not name.strip().title():
            print("\nPlease enter a name.")
            continue
        if not isinstance(name.strip().title(), str):
            print("\nPlease enter a valid name.")
            continue
        name = name.strip().title()
        break
    birth_year = get_int("Birth Year: ",1970,2026)
    choice = get_int("Position 1)GK 2)DF 3)MF 4)FW: ",1,4)
    position = Position(positions[choice-1])
    while True:
        jersey_number = get_int("Jersey Number: ",1,99)
        if not Model.jersey_used(jersey_number):
            break
        print("That number is already in use.")
    salary = get_int("Salary/year: ",0,1000000000)
    club = input("Previous club (can be empty): ").strip().title()
    Model.add_player(name,birth_year,position,jersey_number,salary,club)
    print(f"Successfully added player {name.strip().title()}")



def remove_player():
    pass


def edit_player():
    if not Model.players:
        print("\nNo players selected.")
        return

    print_table(Model.players)
    player_id = get_int("\nPlayer ID(0 to cancel): ",0,100)
    if player_id==0:
        print("Cancelled.")
        return

    player=None
    for p in Model.players:
        if p.player_id == player_id:
            player=p
            break

    if player is None:
        print("Player{player_id} not found.")
        return

    while True:
        print_table([player])
        print("Edit:1)Name 2)Birth year 3)Position 4)Jersey Number 5)Salary 6)Previous club 0)Cancelled")
        choice = get_int("Choice:",0,6)
        if choice == 1:
            player.name = get_text("Name: ")
            print("Name updated.")
        elif choice == 2:
            player.birth_year = get_int("Birth Year: ",1970,2026)
            print("Birth year updated.")
        elif choice == 3:
            option = get_int("New position 1)GK 2)DF 3)MF 4)FW: ", 1, 4)
            player.position = Position(positions[option - 1])
            print("Position updated.")
        elif choice == 4:
            while True:
                jersey_number = get_int("New jersey Number: ", 1, 99)
                if jersey_number!=player.jersey_number and Model.jersey_used(jersey_number):
                    print("That number is already in use.")
                else:
                    player.jersey_number = jersey_number
                    print("Jersey number updated.")
                    break
        elif choice == 5:
            player.salary = get_int("Salary/year: ",0,1000000000)
            print("Salary updated.")
        elif choice == 6:
            player.previous_club = input("New previous club (can be empty): ").strip().title()
            print("Previous club updated.")
        elif choice == 0:
            print("Player updated.")
            return


def search_player():
    pass


def sort_players():
    choice = get_int("Sort by 1)position 2)birth year 3)salary: ", 1, 3)
    if choice == 1:
        result = []
        for position in positions:
            for p in Model.players:
                if p.position.value == position:
                    result.append(p)
        print_table(result)
        return result
    if choice == 2:
        result=list(Model.players)
        for i in range (len(result)):
            for j in range (len(result)-1-i):
                if result[j].birth_year < result[j+1].birth_year:
                    result[j], result[j+1] = result[j+1], result[j]
        print_table(result)
        return result
    else:
        result = list(Model.players)
        option = get_int("1)ascending 2)descending: ",1,2)
        if option == 1:
            for i in range(len(result)):
                for j in range(len(result) -1 -i):
                    if result[j].salary > result[j+1].salary:
                        result[j], result[j+1] = result[j+1], result[j]
            print_table(result)
            return result
        else:
            for i in range(len(result)):
                for j in range(len(result) -1 -i):
                    if result[j].salary < result[j+1].salary:
                        result[j], result[j+1] = result[j+1], result[j]
            print_table(result)
            return result

def get_int_of_filter(prompt:str,low_sf:int,high_sf:int):
    while True:
      filter_data1 = input(prompt).strip()
      if filter_data1 =='':
        print('The salary of the players should be an integer.So enter an integer,Please')
        continue
      try:
        value_sf = int(filter_data1)
      except ValueError:
        print('The salary of the player should be an integer.So enter an integer,Please')
        continue
      if low_sf <= value_sf <= high_sf:
        return value_sf
      else:
        print(f'   The salary of the players must be between {low_sf} and {high_sf} bro')



def filter_salary():
    low_sf = get_int_of_filter('The lower bound of the salary is :',0,1000000000)
    high_sf = get_int_of_filter('The upper bound of the salary is :',low_sf,1000000000)

    result_sf = []
    for x_sf in Model.players:
        if low_sf<=x_sf.salary<=high_sf:
            result_sf.append(x_sf)
    if not result_sf:
        print(f'\n No player owns the salary between {low_sf} and {high_sf}')
        return result_sf
    print(f'\n Player(s) who earn the salary between {low_sf} and {high_sf} are shown below')
    print_table(result_sf)
    return result_sf
#####The function and variety that have '_sf' tail are for the function of sorting players with the salary .So don't use it again.


def main():
    running = True
    while running:
        show_menu()
        choice = input("\nEnter your choice: ")
        if choice == "1":
            add_player()
        elif choice == "2":
            remove_player()
        elif choice == "3":
            print_table(Model.players)
        elif choice =="4":
            edit_player()
        elif choice =="5":
            search_player()
        elif choice =="6":
            sort_players()
        elif choice == "7":
            filter_salary()
        elif choice == "0":
            running = False
            print("\nGoodbye!")
        else:
            print("Please enter a valid option")

if __name__ == "__main__":
    main()


