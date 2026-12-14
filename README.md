Tic-Tac-Toe in Python
A simple command-line Tic-Tac-Toe game built with Python. Play against a friend or challenge the computer, which uses the minimax algorithm to choose optimal moves.
Features
Two-player mode (X vs O)
Player vs computer mode
Unbeatable computer opponent using minimax
Input validation for invalid or occupied squares
Automatic win and draw detection
Unit tests using Python's built-in `unittest`
Requirements
Python 3.8 or newer
No external packages required
How to run
Download or clone this repository.
Open a terminal in the project folder.
Run:
```bash
python main.py
```
On some systems, use `python3 main.py`.
Choose `1` for two players or `2` to play against the computer. Enter a square number from 1 to 9:
```text
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```
Run the tests
From the project folder, run:
```bash
python -m unittest discover -s tests -v
```
Project structure
```text
tic-tac-toe-python/
├── main.py
├── game.py
├── tests/
│   └── test_game.py
├── README.md
└── .gitignore
```
Upload to GitHub
Create a new empty repository on GitHub, then run these commands from this project folder:
```bash
git init
git add .
git commit -m "Add Python Tic-Tac-Toe game"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the remote URL with your own GitHub repository URL.
License
This project is open source and available under the MIT License.
