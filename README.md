# Tic Tac Toe (Python + Tkinter)

A desktop version of my favourite childhood game, known in Nigeria as "X and O".

## Features

- **Single Player** against the computer, or **Two Player** on one screen
- The computer plays sensibly: it takes a winning move, blocks yours, then prefers the centre and corners
- Live turn indicator and running score (wins and ties), reset when you change mode
- The winning line is highlighted at the end of each round
- X always starts; start a new round or change mode at any time

## Requirements

- Python 3.8 or later
- Tkinter (included with most Python installs)

## Run the game

```bash
python main.py
```

## Run the tests

The game logic (win detection and the computer's move choice) is kept separate from the window code, so it can be tested on its own:

```bash
python -m unittest discover -s tests
```

## License

MIT. See [LICENSE](LICENSE).

## Author

**Adefela Shittu**: [GitHub](https://github.com/adefelashittu) · [LinkedIn](https://www.linkedin.com/in/adefela-shittu) · [Portfolio](https://adefela-portfolio.netlify.app)
