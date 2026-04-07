# Donkey Kong CLI

A terminal-based clone of the classic arcade game Donkey Kong, written in Python.

## Requirements

This game uses the standard Python `curses` library, which is built-in on most Unix-like systems (Linux, macOS).

*   Python 3.x

*(Note: Windows users may need to install the `windows-curses` package via `pip install windows-curses` as the standard `curses` library is not available by default on Windows).*

## How to Run

1. Open your terminal.
2. Navigate to the directory containing `game.py`.
3. Run the following command:

```bash
python3 game.py
```

## Game Controls

*   **Left Arrow:** Move left
*   **Right Arrow:** Move right
*   **Up Arrow:** Climb up ladders
*   **Down Arrow:** Climb down ladders
*   **Spacebar:** Jump
*   **q:** Quit the game (from anywhere)
*   **r:** Restart the game (from Game Over or Win screen)

## Gameplay

*   You play as Mario (`M`), starting at the bottom left.
*   Your goal is to reach Pauline (`P`) at the top of the level.
*   Avoid the barrels (`O`) thrown by Donkey Kong (`D`).
*   Climb ladders (`H`) to move between platforms (`=`).
*   If a barrel hits you, it's Game Over!
