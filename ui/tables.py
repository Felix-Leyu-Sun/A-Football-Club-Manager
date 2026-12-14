from ui.colors import color
from colorama import Fore


def print_table(players):
    if not players:
        print(f'{color('\nNo players selected.', Fore.LIGHTRED_EX)}')
        return

    header = (
        f"{'Row':<6}{'ID':<5}{'Name':<22}{'Born':<6}"
        f"{'Pos':<5}{'Shirt':<7}{'Salary/year/£':^14}{'Previous club':^20}"
    )
    print("\n" + header)
    print("-" * len(header))

    for row, p in enumerate(players, start=1):
        print(
            f"{row:<6}{p.player_id:<5}{p.name:<22}{p.birth_year:<6}"
            f"{p.position.value:<5}{p.jersey_number:<7}"
            f"{p.salary:^14}{p.previous_club:^20}"
        )

    print()


def print_table2():
    print("\n===Edit===")
    print('1.Name')
    print('2.Birth year')
    print('3.Position')
    print('4.Jersey number')
    print('5.Salary')
    print('6.Previous club')
    print('0.Done')

