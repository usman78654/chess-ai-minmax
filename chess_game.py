# chess_game.py
# Assignment 03 - Chess Game using Minimax with Alpha-Beta Pruning
# Student: [M. Usman Tariq / 22i-2459]
#
# This program implements a playable chess game on the command line.
# The human player (White) plays against the computer (Black).
# The computer uses a minimax algorithm with alpha-beta pruning to decide on moves.


import chess
import math
from colorama import init, Fore, Style

# Initialize colorama for colored output on the terminal.
init(autoreset=True)

# Defining symbols for the pieces
white_pieces = {
    chess.PAWN: "♙",
    chess.KNIGHT: "♘",
    chess.BISHOP: "♗",
    chess.ROOK: "♖",
    chess.QUEEN: "♕",
    chess.KING: "♔"
}

black_pieces = {
    chess.PAWN: "♟",
    chess.KNIGHT: "♞",
    chess.BISHOP: "♝",
    chess.ROOK: "♜",
    chess.QUEEN: "♛",
    chess.KING: "♚"
}

def evaluate_board(board):

    if board.is_checkmate():
        if board.turn:  # White's turn means white was checkmated.
            return -9999
        else:
            return 9999

    piece_values = {
        chess.PAWN: 1,
        chess.KNIGHT: 3,
        chess.BISHOP: 3,
        chess.ROOK: 5,
        chess.QUEEN: 9,
        chess.KING: 0  # King is not assigned a value as checkmate is handled separately.
    }
    evaluation = 0
    for piece in board.piece_map().values():
        if piece.color == chess.WHITE:
            evaluation += piece_values[piece.piece_type]
        else:
            evaluation -= piece_values[piece.piece_type]
    
    return evaluation

def minimax(board, depth, alpha, beta, maximizing_player):
    """
    Minimax algorithm with Alpha-Beta Pruning.
    """
    if depth == 0 or board.is_game_over():
        return evaluate_board(board), None

    best_move = None

    if maximizing_player:
        max_eval = -math.inf
        for move in board.legal_moves:
            board.push(move)
            evaluation, _ = minimax(board, depth - 1, alpha, beta, False)
            board.pop()
            if evaluation > max_eval:
                max_eval = evaluation
                best_move = move
            alpha = max(alpha, evaluation)
            if beta <= alpha:
                break
        return max_eval, best_move
    else:
        min_eval = math.inf
        for move in board.legal_moves:
            board.push(move)
            evaluation, _ = minimax(board, depth - 1, alpha, beta, True)
            board.pop()
            if evaluation < min_eval:
                min_eval = evaluation
                best_move = move
            beta = min(beta, evaluation)
            if beta <= alpha:
                break
        return min_eval, best_move

def get_computer_move(board, depth=3):
    """
    Computes the best move for the computer using minimax with alpha-beta pruning.
    """
    _, best_move = minimax(board, depth, -math.inf, math.inf, maximizing_player=False)
    return best_move

def get_user_move(board):
    """
    Prompts the user for a move and validates it.
    """
    while True:
        try:
            user_input = input("Enter your move (in algebraic or UCI notation, e.g., e2e4 or Nf3): ").strip()
            try:
                move = board.parse_san(user_input)
            except Exception:
                move = chess.Move.from_uci(user_input)
            if move in board.legal_moves:
                return move
            else:
                print("Illegal move. Please try again.")
        except Exception as e:
            print("Invalid input. Please enter a valid move.")

def print_board(board):

    file_labels = "  a b c d e f g h"
    print(file_labels)

    # Iterate over ranks 8 to 1
    for rank in range(8, 0, -1):
        row_str = f"{rank} "  # Rank number at the beginning of the row
        for file in range(8):
            square = chess.square(file, rank - 1)
            piece = board.piece_at(square)
            if piece is None:
                row_str += ". "
            else:
                if piece.color == chess.WHITE:
                    symbol = white_pieces[piece.piece_type]
                    colored_piece = Fore.WHITE + symbol + Style.RESET_ALL
                else:
                    symbol = black_pieces[piece.piece_type]
                    # Using LIGHTBLACK_EX for better visibility
                    colored_piece = Fore.LIGHTBLACK_EX + symbol + Style.RESET_ALL
                row_str += colored_piece + " "
        print(row_str)
    print(file_labels)
    print("")  # Blank line for spacing

def main():
    print("Welcome to the Chess Game!")
    print("You are playing as White and will make the first move.")
    print("Moves are entered in Algebraic (e.g., Nf3) or UCI (e.g., g1f3) notation.")
    print("Let's begin!\n")
    
    board = chess.Board()
    move_history = []

    while not board.is_game_over():
        print_board(board)

        if board.turn == chess.WHITE:
            print("Your turn (White):")
            user_move = get_user_move(board)
            board.push(user_move)
            move_history.append(user_move)
        else:
            print("Computer's turn (Black). Computer is thinking...")
            computer_move = get_computer_move(board, depth=4)
            if computer_move is None:
                print("No legal moves for computer!")
                break
            # Get SAN notation for the move before pushing it to the board.
            comp_move_san = board.san(computer_move)
            board.push(computer_move)
            move_history.append(computer_move)
            print(f"Computer played: {comp_move_san}")

    print_board(board)
    if board.is_checkmate():
        if board.turn == chess.WHITE:
            print("Checkmate! Computer (Black) wins!")
        else:
            print("Checkmate! You (White) win!")
    elif board.is_stalemate():
        print("Stalemate! It's a draw.")
    else:
        print("Game over!")

    print("\nMove History:")
    temp_board = chess.Board()
    san_moves = []
    for move in move_history:
        san_moves.append(temp_board.san(move))
        temp_board.push(move)
    print(" ".join(san_moves))

if __name__ == "__main__":
    main()
