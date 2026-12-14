from models.player import Position
import services.roster
from ui.tables import print_table
from services import validation
from datetime import date
from ui.colors import color
from colorama import Fore
from ui.tables import print_table2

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
def get_int(prompt, low, high=None):
    while True:
        try:
            value = int(input(prompt))

            if value < low:
                print(f'{color("Please enter a number greater than or equal to {low}.", Fore.LIGHTRED_EX)}')
            elif high is not None and value > high:
                print(f'{color('Please enter a number less than or equal to {high}.', Fore.LIGHTRED_EX)}')
            else:
                return value

        except ValueError:
            print(f'{color('Please enter a valid integer.', Fore.LIGHTRED_EX)}')


def get_text(prompt:str):
    """the template for getting a text from the user"""
    while True:
        initial_data = input(prompt).strip().title()
        if initial_data != "":
            return initial_data
        else:
            print(f'{color("Enter shouldn't be blank.", Fore.LIGHTRED_EX)}')
            continue


#-----------------------running code-------------------------
def add_player():
    """you can add a player with this function and be careful as there's some validation code"""
    name = get_text("Name: ")
    birth_year = get_int("Birth Year: ",validation.MIN_BIRTH_YEAR,date.today().year)
    choice = get_int("Position 1)GK 2)DF 3)MF 4)FW: ",1,4)
    position = Position(positions[choice-1])
    while True:
        jersey_number = get_int("Jersey Number: ",1,validation.MAX_JERSEY_NUMBER)
        if not services.roster.jersey_used(jersey_number):
            break
        return color('That number is already in use.', Fore.LIGHTRED_EX)
    salary = get_int("Salary/year: ",0,validation.MAX_SALARY)
    club = input("Previous club (can be empty): ").strip().title()
    player = services.roster.add_player(name, birth_year, position,jersey_number, salary, club)
    if player is None:
        print(f'{color('Unable to add player. Please check the details.', Fore.LIGHTRED_EX)}')
    else:
        print(f'{color('\nSuccessfully added player {name}', Fore.LIGHTGREEN_EX)}')



def remove_player():
    """you can remove a player with this function and be careful as there's some validation code"""
    if not services.roster.players:
        print(f"{color('\nNo players have been added.', Fore.LIGHTRED_EX)}")
        return

    print_table(services.roster.players)

    player_id = get_int("\nPlayer ID (0 to cancel): ", 0)

    if player_id == 0:
        print("Cancelled.")
        return

    if services.roster.remove_player(player_id):
        print(f'{color('Player {player_id} has been removed.', Fore.LIGHTGREEN_EX)}')
    else:
        print(f'{color('Player {player_id} was not found.', Fore.LIGHTRED_EX)}')


def edit_player():
    """in this function you can change some aspects of a player"""
    if not services.roster.players:
        print(f'{color('\nNo players have been added.', Fore.LIGHTRED_EX)}')
        return

    print_table(services.roster.players)

    player_id = get_int("\nPlayer ID (0 to cancel): ", 0)

    if player_id == 0:
        print("Cancelled.")
        return

    player = services.roster.find_player_by_id(player_id)

    if player is None:
        print(f'{color('Player {player_id} was not found.', Fore.LIGHTRED_EX)}')
        return

    while True:
        # Keep your existing editing logic here.
        print_table2()

        choice = get_int("Choice: ", 0, 6)

        if choice == 1:
            name = get_text("Name: ")
            if services.roster.edit_player(player, "name", name):
                print(f'{color('update successfully.', Fore.LIGHTGREEN_EX)}')
            else:
                print(f'{color('Unable to update name.', Fore.LIGHTRED_EX)}')

        elif choice == 2:
            birth_year = get_int("Birth year: ", 1970, 2026)
            if services.roster.edit_player(player, "birth_year", birth_year):
                print(f'{color('update successfully.', Fore.LIGHTGREEN_EX)}')
            else:
                print(f'{color('Unable to update birth_year.', Fore.LIGHTRED_EX)}')

        elif choice == 3:
            option = get_int("New position 1) GK 2) DF 3) MF 4) FW: ",1,4)

            position = Position(positions[option - 1])
            if services.roster.edit_player(player, "position", position):
                print(f'{color('Position updated.', Fore.LIGHTGREEN_EX)}')
            else:
                print(f'{color('Unable to update position.', Fore.LIGHTRED_EX)}')

        elif choice == 4:
            while True:
                jersey_number = get_int(
                    "New jersey number: ", 1, 99
                )

                if services.roster.edit_player(player, "jersey_number", jersey_number):
                    print(f'{color('Jersey number updated.', Fore.LIGHTGREEN_EX)}')
                    break

                print(f'{color('That number is already in use.', Fore.LIGHTRED_EX)}')

        elif choice == 5:
            salary = get_int("Salary/year: ", 0, 1000000000)
            if services.roster.edit_player(player, "salary", salary):
                print(f'{color('Salary updated.', Fore.LIGHTGREEN_EX)}')
            else:
                print(f'{color('Invalid salary.', Fore.LIGHTRED_EX)}')

        elif choice == 6:
            previous_club = input(
                "New previous club (can be empty): "
            ).strip().title()

            if services.roster.edit_player(player, "previous_club", previous_club ):
                print(f'{color('update successfully.', Fore.LIGHTGREEN_EX)}')
            else:
                print(f'{color('Unable to update previous club.', Fore.LIGHTRED_EX)}')

        elif choice == 0:
            print("Finished editing.")
            return


def search_player():
    if not services.roster.players:
        print(f'{color('\nNo players selected.', Fore.LIGHTRED_EX)}')
        return

    name = get_text("Enter player name: ")
    player = services.roster.find_player_by_name(name)

    if player is None:
        print(f'{color('Player named {name} was not found.', Fore.LIGHTRED_EX)}')
        return

    print_table([player])


def sort_players():
    """in this function you can sort players according to their salary and position"""
    if not services.roster.players:
        print(f'{color('\nNo players selected.', Fore.LIGHTRED_EX)}')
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


def filter_salary():
    """in this function you can filter players according to their salary or position"""
    if not services.roster.players:
        print(f'{color('\nNo players selected.', Fore.LIGHTRED_EX)}')
        return []

    low_sf = get_int("Minimum salary: ",0,validation.MAX_SALARY)

    high_sf = get_int("Maximum salary: ",low_sf,validation.MAX_SALARY)

    result_sf = services.roster.filter_by_salary(low_sf, high_sf)
    if not result_sf:
        print(f'{color('\n No player owns the salary between {low_sf} and {high_sf}', Fore.LIGHTRED_EX)}')
        return result_sf
    print(f'{color('\n Player(s) who earn the salary between {low_sf} and {high_sf} are shown below', Fore.LIGHTGREEN_EX)}')
    print_table(result_sf)
    return result_sf
"""The function and variety that have '_sf' tail are for the function of sorting players with the salary .
So don't use it again."""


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
            print(f'{color('Please enter a valid option', Fore.LIGHTRED_EX)}')
