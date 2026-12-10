def print_table(players):
    """the template for printing a table"""
    if not players:
        print("\nNo players selected.")
        return
    header = (f"{'ID':<4}{'Name':<22}{'Born':<6}{'Pos':<5}{'No.':<5}"
              f"{'salary/year/£':^14}{'previous_club':^20}")
    print("\n" + header)
    print("-" * len(header))
    for p in players:
        print(f"{p.player_id:<4}{p.name:<22}{p.birth_year:<6}"
              f"{p.position.value:<5}{p.jersey_number:<5}"
              f"{p.salary:^14}{p.previous_club:^20}")
    print()