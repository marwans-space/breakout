# Breakout

A Breakout game built with Python and Pygame.

## Requirements

- Python 3
- Pygame

Install Pygame if needed:

```powershell
python -m pip install pygame
```

## Run

From the project directory:

```powershell
python main.py
```

## Build a standalone Windows app

The standalone build opens without a terminal window and includes the sounds.
Build it with Python 3.11:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-build.txt
.\.venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --onefile --windowed --name Breakout --add-data "..\sounds;sounds" --specpath build --distpath dist --workpath build\work main.py
```

After building, double-click `dist\Breakout.exe` to play.

## Controls

- **Left Arrow / A**: Move the paddle left
- **Right Arrow / D**: Move the paddle right
- **Space**: Start the game; after game over or victory, restart
- **Escape**: Quit

## Gameplay

- Hit bricks with the ball to score points.
- Every 15 points, paddle speed increases by 1 and ball speed by 2.
- Clear each wave to generate a larger wave, up to the final wave.
- The game displays a victory screen when the final wave is cleared.
- The high score lasts for the current run of the program; it is not saved between launches.

## Sound effects

OGG sound effects are in the `sounds` folder. They are from Kenney's CC0-licensed [Impact Sounds](https://kenney.nl/assets/impact-sounds) and [Interface Sounds](https://kenney.nl/assets/interface-sounds) packs.
