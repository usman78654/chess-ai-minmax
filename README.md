# Chess AI Minimax

A command-line chess game where you play against an AI opponent that uses the **Minimax Algorithm with Alpha-Beta Pruning** to make intelligent moves.

## Features

✨ **Game Features:**
- Play chess against a computer AI
- Full chess rule support (checkmate, stalemate detection)
- Move history tracking
- Support for both algebraic (e.g., Nf3) and UCI (e.g., g1f3) notation
- Colored Unicode chess pieces for better visualization
- Command-line interface with rank/file coordinates

🤖 **AI Algorithm:**
- **Minimax Algorithm** with Alpha-Beta Pruning for optimal move selection
- Configurable search depth (default: 4)
- Piece-value-based board evaluation
- Efficient pruning to reduce computation time

## Requirements

- Python 3.7+
- `chess` library
- `colorama` library

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run the game:

```bash
python chess_game.py
```

**How to Play:**
1. You play as White and make the first move
2. Enter moves in **Algebraic notation** (e.g., `Nf3`, `e4`) or **UCI notation** (e.g., `g1f3`, `e2e4`)
3. The computer (Black) will calculate its move using Minimax with Alpha-Beta Pruning
4. The game ends when checkmate, stalemate, or other game-over conditions occur
5. Move history is displayed at the end

## Example Game

```
Welcome to the Chess Game!
You are playing as White and will make the first move.
Moves are entered in Algebraic (e.g., Nf3) or UCI (e.g., g1f3) notation.
Let's begin!

  a b c d e f g h
8 ♜ ♞ ♝ ♛ ♚ ♝ ♞ ♜ 8
7 ♟ ♟ ♟ ♟ ♟ ♟ ♟ ♟ 7
6 . . . . . . . . 6
5 . . . . . . . . 5
4 . . . . . . . . 4
3 . . . . . . . . 3
2 ♙ ♙ ♙ ♙ ♙ ♙ ♙ ♙ 2
1 ♖ ♘ ♗ ♕ ♔ ♗ ♘ ♖ 1
  a b c d e f g h

Your turn (White):
Enter your move (in algebraic or UCI notation, e.g., e2e4 or Nf3): 
```

## Project Structure

```
chess-ai-minimax/
├── chess_game.py       # Main game implementation
├── requirements.txt    # Project dependencies
├── README.md          # This file
└── .gitignore         # Git ignore rules
```

## Algorithm Details

### Minimax with Alpha-Beta Pruning

The computer uses the Minimax algorithm to evaluate possible moves:

1. **Minimax Search**: Recursively explores all possible moves up to a defined depth
2. **Alpha-Beta Pruning**: Eliminates branches that won't affect the final decision, significantly reducing computation
3. **Board Evaluation**: Uses piece values to assess board positions:
   - Pawn: 1
   - Knight: 3
   - Bishop: 3
   - Rook: 5
   - Queen: 9
   - King: Mates evaluated as ±9999

### Search Depth

- Default depth: **4 half-moves** (provides good balance between move quality and computation time)
- Can be adjusted in the `get_computer_move()` function

## Author

**M. Usman Tariq** (22i-2459)  
Assignment 03 - AI Course

## License

This project is provided as-is for educational purposes.
