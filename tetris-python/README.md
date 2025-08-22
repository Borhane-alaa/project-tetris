# Tetris Python Game

This project is a Tetris-like game implemented in Python that can run both as a standalone application and in a web browser. 

## Project Structure

```
tetris-python
├── src
│   ├── main.py            # Entry point for the standalone version of the game
│   ├── game               # Contains game logic and piece definitions
│   │   ├── __init__.py    # Marks the game directory as a package
│   │   ├── tetris.py      # Manages game state and user input
│   │   └── pieces.py      # Defines Tetris pieces and their behaviors
│   ├── web                # Contains web server setup
│   │   ├── __init__.py    # Marks the web directory as a package
│   │   └── app.py         # Sets up the web server to serve the game
│   └── utils              # Contains utility functions
│       └── helpers.py     # Provides helper functions for the game
├── requirements.txt       # Lists project dependencies
├── README.md              # Documentation for the project
└── setup.py               # Configuration for packaging the project
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd tetris-python
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the standalone game:
   ```
   python src/main.py
   ```

4. To run the game in a web browser, execute:
   ```
   python src/web/app.py
   ```

## Usage

- Use the arrow keys to move and rotate the Tetris pieces.
- The game will continue until the pieces stack to the top of the board.

## Contributing

Feel free to submit issues or pull requests for improvements or bug fixes. 

## License

This project is licensed under the MIT License.