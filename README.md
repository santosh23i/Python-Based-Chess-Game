# Python Based Chess Game

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-FFCA28)
![python-chess](https://img.shields.io/badge/Library-python--chess-306998)

A chess game developed using Python, Tkinter, and the python-chess library. It features a graphical chessboard, Unicode chess pieces, move validation, and interactive mouse controls.

## Features

- Graphical chessboard using Tkinter.
- Unicode symbols for black and white chess pieces.
- Interactive mouse-based piece selection and movement.
- Legal move validation using python-chess.
- Highlighting of the selected square.
- Automatic queen promotion for pawns reaching the last rank.
- Alternating chessboard colors.
- Turn-based gameplay for two players.

## Technologies Used

- **Python** — Core programming language.
- **Tkinter** — Graphical user interface.
- **python-chess** — Chessboard representation, legal moves, and game rules.

## Requirements

- Python 3.9 or later.
- Tkinter.
- python-chess.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/santosh23i/Python-Based-Chess-Game.git
```

### 2. Navigate to the Project Directory

```bash
cd Python-Based-Chess-Game
```

### 3. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 4. Activate the Virtual Environment

```bash
source venv/bin/activate
```

### 5. Install the Required Library

```bash
pip install chess
```

### 6. Run the Application

```bash
python3 main.py
```

Replace `main.py` with your Python filename if it is different.

## How to Play

1. Launch the application.
2. Click a piece belonging to the player whose turn it is.
3. Click the destination square to move the selected piece.
4. Only legal moves are accepted.
5. Continue playing by alternating turns between White and Black.

## Project Structure

```text
Python-Based-Chess-Game/
├── main.py
├── README.md
└── venv/
```

The project structure assumes your Python source file is named `main.py`. The `venv/` directory is created when you set up the virtual environment and should not be committed to GitHub.

## Future Improvements

- Display legal moves for selected pieces.
- Add check, checkmate, and stalemate notifications.
- Add move history and undo functionality.
- Implement castling and en passant move indicators.
- Add a restart game option.
- Improve the interface with player controls and game status information.

## Author

**GitHub:** [@santosh23i](https://github.com/santosh23i)
