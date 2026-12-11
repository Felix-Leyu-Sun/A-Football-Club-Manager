def print_table(players):
    if not players:
        print("\nNo players selected.")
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