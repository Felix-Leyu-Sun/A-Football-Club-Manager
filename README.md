# A-Football-Club-Manager

A Python command-line application for managing the player roster of a single football club. The club manager can add players, update their details, search the roster, and review annual salaries.

## Version 1.0

The first version includes player registration, list display, editing, removal, exact-name search, sorting, and salary filtering. The program checks numeric input and prevents two players from using the same shirt number. It also gives feedback when the roster is empty or a player cannot be found.

Player records are stored in memory during each session. The roster starts empty when the program is reopened.

## How to Run

1. Download or clone the repository and open the project folder in PyCharm.
2. Select your Python interpreter.
3. Open `Driver.py` and click **Run**.

You can also run the program from a terminal opened in the project folder:

```bash
python Driver.py
```

## Menu Guide

| Option | Action | How to use it |
|---|---|---|
| `1` | Add player | Enter the player's name, birth year, position, shirt number, annual salary, and optional previous club. The program assigns a player ID. |
| `2` | Remove player | View the roster and enter the ID of the player to remove. Enter `0` to cancel. |
| `3` | View all players | Display the current roster and player details. |
| `4` | Edit player | Enter a player ID, then choose which field to update. |
| `5` | Search player | Enter the player's full name to display the first exact match. |
| `6` | Sort players | Display the roster sorted by position, birth year, or salary. Salary can be sorted in ascending or descending order. |
| `7` | Filter by salary | Enter a minimum and maximum annual salary to display players within that range, including both limits. |
| `0` | Exit | Close the program. |

## Project Structure

| File | Responsibility |
|---|---|
| `Class.py` | Defines the `Player` class and the four positions: `GK`, `DF`, `MF`, and `FW`. |
| `Model.py` | Holds the player list, assigns player IDs, adds players, and checks shirt numbers. |
| `Driver.py` | Starts the program and handles menus, user input, roster display, and the current editing, removal, search, sorting, and filtering workflows. |

## Team Members and Responsibilities

| Team member | Role | Main contributions |
|---|---|---|
| Felix(Leyu Sun) | Team leader | planning the work, implementing all functions in the “some tools” section of driver.py, completing the add player, sort player, and main functions in the running codes section, and finishing model.py and class.py, and debug |
| Hangwei Xu | Team member | implementing the edit player function in the running codes section of driver, debug|
| Xinzhou Jiang | Team member | implementing the remove player and search player in the running codes section of driver, debug|
| Yishi Yang | Team member | implementing the filter player and get int of filter in the running codes section of driver, debug|

## Planned Improvements

- Organize the code into packages for player data, roster operations, and the user interface.
- Add JSON storage so player records can be saved and restored between sessions.
- Build a graphical interface with a roster table and forms for adding and editing players.
- Improve the console layout and extend validation and search.

