# Tic-Tac-Toe (X-O) — OOP Python

## Run
1. Install Python 3.8 or newer.
2. Make sure Tkinter is available (it is included with most standard Windows Python installations).
3. Open a terminal in this folder.
4. Run: `python main.py`

## Features
- Graphical interface using Tkinter.
- Player vs Player mode.
- Player vs Computer mode.
- Easy (random) and Medium (win/block) computer levels.
- Win/draw detection, new game, and score reset.
- Input is limited to empty squares; occupied squares cannot be selected.

## OOP design
- `Board`: encapsulates the 3×3 grid and move validation.
- `Player`: abstract-style base class defining `choose_move`.
- `HumanPlayer` and `ComputerPlayer`: inheritance and polymorphism.
- `RandomStrategy` and `SmartStrategy`: interchangeable computer strategies.
- `TicTacToeApp`: separates the GUI and game control from the board rules.

## OOP concepts
- Encapsulation: board data and operations are managed through the `Board` class.
- Abstraction: `Player` defines the common player interface.
- Inheritance: human and computer players inherit from `Player`.
- Polymorphism: the game calls `choose_move()` on different player types.

## Suggested UML (text)
Player (base)
├── HumanPlayer
└── ComputerPlayer ── uses Strategy
    ├── RandomStrategy
    └── SmartStrategy

TicTacToeApp ── has a Board and controls the players
Board ── stores 9 cells and checks moves, wins, and draws
