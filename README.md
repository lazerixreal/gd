# Free Geometry Dash

A free, open-source implementation of Geometry Dash built with Python and Pygame.

## Features

- Classic Geometry Dash gameplay
- Multiple game modes (Cube, Ship, etc.)
- Level editor
- Custom level support
- Sound and music support
- Score tracking

## Requirements

- Python 3.8+
- Pygame 2.0+

## Installation

```bash
# Clone the repository
git clone https://github.com/lazerixreal/gd.git
cd gd

# Install dependencies
pip install -r requirements.txt

# Run the game
python main.py
```

## Project Structure

```
gd/
├── src/
│   ├── game.py           # Main game logic
│   ├── player.py         # Player/sprite mechanics
│   ├── level.py          # Level management
│   ├── physics.py        # Physics engine
│   ├── ui.py             # UI components
│   └── utils.py          # Utility functions
├── assets/
│   ├── sprites/          # Game sprites
│   ├── sounds/           # Sound effects
│   └── music/            # Background music
├── levels/               # Game levels
├── config.py             # Game configuration
├── main.py              # Entry point
└── requirements.txt      # Python dependencies
```

## Controls

- **Jump/Click**: Spacebar or Mouse Click
- **Pause**: P
- **Quit**: ESC

## Development

Contributions are welcome! Please feel free to submit pull requests or open issues.

## License

MIT License - See LICENSE file for details
