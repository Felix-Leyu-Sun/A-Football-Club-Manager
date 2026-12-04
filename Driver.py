from datetime import date

from Class import Position
import Model

POSITIONS = [Position.GK, Position.DF, Position.MF, Position.FW]


def show_menu():
    print("\n=== Football Player Manager ===")
    print("1. Add player")
    print("2. Remove player")
    print("3. View all players")
    print("4. Edit player")
    print("5. Search players (name / previous club)")
    print("6. Sort players")
    print("7. Filter by salary")
    print("0. Exit")

def get_int(prompt, low, high):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"Please enter a number from {low} to {high}.")


def get_text(prompt, allow_blank=False):
    while True:
        value = input(prompt).strip()
        if value or allow_blank:
            return value
        print("This field cannot be blank.")

def print_table(player_list):
    if not player_list:
        print("\nNo players found.")
        return
    header = (f"{'ID':<5}{'Name':<22}{'Born':<7}{'Pos':<6}"
              f"{'No.':<6}{'Salary/year':>14}  {'Previous club':<20}")
    print("\n" + header)
    print("-" * len(header))
    for player in player_list:
        print(f"{player.player_id:<5}{player.name:<22}{player.birth_year:<7}"
              f"{player.position.value:<6}{player.jersey_number:<6}"
              f"{player.salary:>14}  {player.previous_club:<20}")


def add_player():
    name = get_text("Name: ").title()
    current_year = date.today().year
    birth_year = get_int("Birth year: ", 1900, current_year)
    print("Position: 1) GK  2) DF  3) MF  4) FW")
    position = POSITIONS[get_int("Choose position: ", 1, 4) - 1]
    while True:
        number = get_int("Jersey number (1-99): ", 1, 99)
        if not Model.jersey_used(number):
            break
        print("That number is already in use. Choose another one.")
        salary = get_int("Salary per year: ", 0, 1_000_000_000)
        club = get_text("Previous club (press Enter if none): ", allow_blank=True).title()
        player = Model.add_player(name, birth_year, position, number, salary, club)
        if player is None:
            print("Player could not be added. Check the name and jersey number.")
        else:
            print(f"Added {player.name} with ID {player.player_id}.")

def remove_player():
    if not Model.players:
        print("There are no players to remove.")
        return
    player_id = get_int("Player ID (0 to cancel): ", 0, max(p.player_id for p in Model.players))
    if player_id == 0:
        print("Cancelled.")
    elif Model.remove_player(player_id):
        print(f"Player {player_id} removed.")
    else:
        print(f"Player {player_id} was not found. Nothing was removed.")

def edit_player():
    if not Model.players:
        print("There are no players to edit.")
        return
    print_table(Model.players)
    player_id = get_int("Player ID (0 to cancel): ", 0, max(p.player_id for p in Model.players))
    if player_id == 0:
        print("Cancelled.")
        return
    player = Model.find_player(player_id)
    if player is None:
        print(f"Player {player_id} was not found.")
        return
    while True:
        print_table([player])
        print("Edit: 1) Name  2) Birth year  3) Position  4) Jersey number")
        print("      5) Salary  6) Previous club  0) Back")
        choice = get_int("Choice: ", 0, 6)
        if choice == 0:
            return
        changes = {}
        if choice == 1:
            changes['name'] = get_text("New name: ").title()
        elif choice == 2:
            changes['birth_year'] = get_int("New birth year: ", 1900, date.today().year)
        elif choice == 3:
            print("Position: 1) GK  2) DF  3) MF  4) FW")
            changes['position'] = POSITIONS[get_int("Choose position: ", 1, 4) - 1]
        elif choice == 4:
            changes['jersey_number'] = get_int("New jersey number: ", 1, 99)
        elif choice == 5:
            changes['salary'] = get_int("New salary per year: ", 0, 1_000_000_000)
        elif choice == 6:
            changes['previous_club'] = get_text("Previous club (Enter for none): ", allow_blank=True).title()
        success, message = Model.update_player(player_id, **changes)
        print(message)
        if success:
            player = Model.find_player(player_id)

def search_player():
    keyword = get_text("Search name or previous club: ")
    print_table(Model.search_players(keyword))


def sort_players():
    if not Model.players:
        print("There are no players to sort.")
        return
    choice = get_int("Sort by 1) position 2) birth year 3) salary: ", 1, 3)
    result = list(Model.players)
    if choice == 1:
        order = {position: index for index, position in enumerate(POSITIONS)}
        result.sort(key=lambda player: order[player.position])
    elif choice == 2:
        result.sort(key=lambda player: player.birth_year, reverse=True)
    else:
        direction = get_int("1) Ascending  2) Descending: ", 1, 2)
        result.sort(key=lambda player: player.salary, reverse=(direction == 2))
    print_table(result)


def filter_salary():
    low = get_int("Minimum salary: ", 0, 1_000_000_000)
    high = get_int("Maximum salary: ", low, 1_000_000_000)
    result = []
    for player in Model.players:
        if low <= player.salary <= high:
            result.append(player)
    print_table(result)

def main():
    while True:
        show_menu()
        choice = input("\nEnter your choice: ").strip()
        if choice == "1":
            add_player()
        elif choice == "2":
            remove_player()
        elif choice == "3":
            print_table(Model.players)
        elif choice == "4":
            edit_player()
        elif choice == "5":
            search_player()
        elif choice == "6":
            sort_players()
        elif choice == "7":
            filter_salary()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid menu choice. Enter a number from 0 to 7.")


if __name__ == "__main__":
    main()
