# A Football Club Manager

A Python command-line application for managing the player roster of a single football club.

## Version Status

| Version | Status | Scope |
| --- | --- | --- |
| V1.0 | Complete | Player registration, viewing, editing, removal, full-name search, sorting, and salary filtering. |
| V2.0 | In progress | Package structure, shared validation, and a roster table with separate row and ID columns are in place. JSON storage is under development. |
| V3.0 | Planned | A graphical interface that shares the roster operations and storage used by the command-line application. |

The current command-line application keeps the roster in memory. Closing the application clears the session, so the next run starts with an empty roster.

## How to Run

1. Clone or download the repository and open the project folder in PyCharm.
2. Select a Python 3 interpreter in the project settings.
3. Open `Driver.py` and click **Run**.

You can also run the application from a terminal in the project folder.

```bash
python Driver.py
```

## Menu Guide

| Option | Action | How to use it |
| --- | --- | --- |
| `1` | Add player | Enter the player's details. The application assigns a player ID. The previous club is optional. |
| `2` | Remove player | Enter the player's ID. Enter `0` to cancel. |
| `3` | View all players | Display the current roster in a table. |
| `4` | Edit player | Enter the player's ID and select a field to update. Enter `0` when finished. |
| `5` | Search player | Enter a full name to display the first exact match. Search ignores letter case. |
| `6` | Sort players | Display the roster by position, birth year, or annual salary. Salary can be sorted in either direction. |
| `7` | Filter by salary | Display players between the minimum and maximum annual salaries, including both limits. |
| `0` | Exit | Close the application. |

Each player has an ID, a name, a birth year, a position (`GK`, `DF`, `MF`, or `FW`), a shirt number, an annual salary in pounds, and an optional previous club. Shirt numbers range from 1 to 99, and each number can belong to only one player on the roster.

In the table, **Row** shows the player's place in the current display. **ID** identifies the player for editing and removal. For example, deleting player ID `1` can move player ID `2` to Row `1`. The remaining player still has ID `2`.

## Project Structure

| File | Responsibility |
| --- | --- |
| `Driver.py` | Starts the command-line application. |
| `models/player.py` | Defines `Player` and the `Position` enum. |
| `services/roster.py` | Manages the roster, player IDs, shirt-number uniqueness, search, sorting, and filtering. |
| `services/validation.py` | Defines shared validation rules for player data and salary ranges. |
| `ui/console.py` | Handles menus, input, and user feedback. |
| `ui/tables.py` | Formats and displays player tables. |
| `ui/colors.py` | Contains a colour-formatting helper for future console use. |
| `storage/json_storage.py` | Contains the initial JSON storage implementation. Integration with the console is in progress. |
| `ui/gui.py` | Reserved for the planned graphical interface. |

## Remaining V2.0 Work

- Connect JSON loading to startup and saving to successful add, edit, and remove operations.
- Verify that changes survive a restart, player IDs stay unique, and invalid save files are preserved.
- Complete the shared input rules in the edit menu and add unit tests for validation, roster operations, and JSON storage.

## Team Members and Contributions

| Team member | Role | V1.0 contributions |
| --- | --- | --- |
| Felix (Leyu Sun) | Team leader | Project planning, console input helpers, player registration, sorting, the main menu, the original player and roster modules, and debugging. |
| Hangwei Xu | Team member | Player editing and debugging. |
| Xinzhou Jiang | Team member | Player removal, search, and debugging. |
| Yishi Yang | Team member | Salary filtering, filter input validation, and debugging. |

## References

- [Leo Li and team, Colorful Smart Apartment System V4.0](https://github.com/Leo-Li77/Colorful-Smart-Apartment-System-Version-4.0). Design reference for package organisation, a small entry point, and console formatting.
