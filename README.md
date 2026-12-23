# Tic-Tac-Toe (X O) 🎮

[![Tests](https://github.com/youssefshawat/tic-tac-toe/actions/workflows/tests.yml/badge.svg)](https://github.com/youssefshawat/tic-tac-toe/actions/workflows/tests.yml)

A Python Tic-Tac-Toe game you can play against a friend or against the
computer, in the terminal or in a **graphical window**. On **hard** difficulty the computer uses the **minimax**
algorithm and never loses — the best you can do is draw.

## Features

- 2-player mode or vs computer (easy / medium / hard)
- Minimax AI with optimal play on hard
- Score tracking across rounds
- Graphical GUI with winning-line highlighting
- Input validation (occupied or out-of-range cells are rejected)
- Game logic separated from the console UI, with unit tests

## Run

```bash
python src/tic_tac_toe_gui.py   # graphical window (Tkinter)
python src/tic_tac_toe.py       # terminal version
```

The GUI has a dark theme, mode/difficulty selectors, a score counter,
and highlights the winning line in green. Tkinter ships with Python on
Windows and macOS; on Linux you may need `sudo apt install python3-tk`.

Cells are numbered 1–9:

```
1 | 2 | 3
--+---+--
4 | 5 | 6
--+---+--
7 | 8 | 9
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Concepts practiced

Classes and state, recursion (minimax), game-tree search, and
separating logic from UI so it can be tested.

---

## Author

**Youssef Shawat** (Youssef Yasser) — AI & Data Science Student @ Alexandria National University | Aspiring AI & Data Engineer

- GitHub: [@youssefshawat](https://github.com/youssefshawat)
- LinkedIn: [youssef-yasser-4310b343a](https://www.linkedin.com/in/youssef-yasser-4310b343a)
- Email: [youssefshawat0@gmail.com](mailto:youssefshawat0@gmail.com)
- WhatsApp: [+20 128 492 6787](https://wa.me/201284926787)
