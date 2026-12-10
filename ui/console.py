from models.player import Position
import services.roster
from ui.tables import print_table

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
        if not services.roster.jersey_used(jersey_number):
            break
        print("That number is already in use.")
    salary = get_int("Salary/year: ",0,1000000000)
    club = input("Previous club (can be empty): ").strip().title()
    services.roster.add_player(name,birth_year,position,jersey_number,salary,club)
    print(f"\nSuccessfully added player {name.strip().title()}")



def remove_player():
    if not services.roster.players:
        print("\nNo players have been input.")
        return
    print_table(services.roster.players)
    player_id = get_int("\nPlayer ID(0 to cancel): ",0,100)
    if player_id ==0:
        print("Cancelled.")
        return
    if services.roster.remove_player(player_id):
        print(f"Successfully removed player {player_id}")
    else:
        print(f"\nPlayer {player_id} was not found.")


def edit_player():
    if not services.roster.players:
        print("\nNo players have been added.")
        return

    print_table(services.roster.players)

    player_id = get_int(
        "\nPlayer ID (0 to cancel): ",
        0,
        services.roster.next_id - 1
    )

    if player_id == 0:
        print("Cancelled.")
        return

    player = services.roster.find_player_by_id(player_id)

    if player is None:
        print(f"Player {player_id} not found.")
        return

    while True:
        print_table([player])

        print(
            "Edit: 1) Name  2) Birth year  3) Position  "
            "4) Jersey number  5) Salary  6) Previous club  0) Done"
        )

        choice = get_int("Choice: ", 0, 6)

        if choice == 1:
            name = get_text("Name: ")
            services.roster.edit_player(player, "name", name)
            print("Name updated.")

        elif choice == 2:
            birth_year = get_int("Birth year: ", 1970, 2026)
            services.roster.edit_player(player, "birth_year", birth_year)
            print("Birth year updated.")

        elif choice == 3:
            option = get_int(
                "New position 1) GK 2) DF 3) MF 4) FW: ",
                1,
                4
            )

            position = Position(positions[option - 1])
            services.roster.edit_player(player, "position", position)
            print("Position updated.")

        elif choice == 4:
            while True:
                jersey_number = get_int(
                    "New jersey number: ", 1, 99
                )

                if services.roster.edit_player(player, "jersey_number", jersey_number):
                    print("Jersey number updated.")
                    break

                print("That number is already in use.")

        elif choice == 5:
            salary = get_int("Salary/year: ", 0, 1000000000)
            services.roster.edit_player(player, "salary", salary)
            print("Salary updated.")

        elif choice == 6:
            previous_club = input(
                "New previous club (can be empty): "
            ).strip().title()

            services.roster.edit_player(player, "previous_club", previous_club)
            print("Previous club updated.")

        elif choice == 0:
            print("Finished editing.")
            return


def search_player():
    if not services.roster.players:
        print("\nNo players selected.")
        return

    name = get_text("Enter player name: ")
    player = services.roster.find_player_by_name(name)

    if player is None:
        print(f"Player named {name} was not found.")
        return

    print_table([player])


def sort_players():
    if not services.roster.players:
        print("\nNo players selected.")
        return []

    choice = get_int(
        "Sort by 1) Position 2) Birth year 3) Salary: ", 1, 3
    )

    ascending = True
    if choice == 3:
        direction = get_int("1) Ascending 2) Descending: ", 1, 2)
        ascending = direction == 1

    result = services.roster.get_sorted_players(choice, ascending)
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
    if not services.roster.players:
        print("\nNo players selected.")
        return []

    low_sf = get_int_of_filter('The lower bound of the salary is :',0,1000000000)
    high_sf = get_int_of_filter('The upper bound of the salary is :',low_sf,1000000000)

    result_sf = services.roster.filter_by_salary(low_sf, high_sf)
    if not result_sf:
        print(f'\n No player owns the salary between {low_sf} and {high_sf}')
        return result_sf
    print(f'\n Player(s) who earn the salary between {low_sf} and {high_sf} are shown below')
    print_table(result_sf)
    return result_sf
#####The function and variety that have '_sf' tail are for the function of sorting players with the salary .So don't use it again.


def run_console():
    running = True
    while running:
        show_menu()
        choice = input("\nEnter your choice: ")
        if choice == "1":
            add_player()
        elif choice == "2":
            remove_player()
        elif choice == "3":
            print_table(services.roster.players)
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

