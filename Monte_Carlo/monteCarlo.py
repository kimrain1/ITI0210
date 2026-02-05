import os 
import random  

# Define constants for the game
ROWS = 6  
COLS = 7  
WIN = 4   

def create_board():
    # Create an empty game board 
    return [[" " for _ in range(COLS)] for _ in range(ROWS)]

def dump_pos(board):
    # Display the current state of the board in the console
    for row in board:
        print("| " + " | ".join(row) + " |")  # Print each row
    print("  0   1   2   3   4   5   6")  # Print column labels

def moves(board):
    # Return a list of columns where a move can be made (where the top row is empty)
    return [col for col in range(COLS) if board[0][col] == " "]

def make_move(board, col, side):
    # Place a piece for the specified player in the chosen column
    for row in reversed(range(ROWS)):  # Start from the bottom row
        if board[row][col] == " ":  # Find the first empty slot
            board[row][col] = side  # Place the piece
            return board  

def is_winner(board, side):
    # Check if the specified player has won
    for row in range(ROWS):
        for col in range(COLS):
            # Check all possible winning lines (horizontal, vertical, diagonal)
            if (check_line(board, row, col, 1, 0, side) or  # Horizontal
                check_line(board, row, col, 0, 1, side) or  # Vertical
                check_line(board, row, col, 1, 1, side) or  # Diagonal \
                check_line(board, row, col, 1, -1, side)):  # Diagonal /
                return True  # Player has won
    return False  # No win found

def check_line(board, row, col, delta_row, delta_col, side):
    # Check if there are enough pieces in a line for a win
    count = 0  # Initialize the count of connected pieces
    for i in range(WIN):
        r = row + delta_row * i  # Calculate the row index
        c = col + delta_col * i  # Calculate the column index
        # Check if the index is within the board and matches the side
        if 0 <= r < ROWS and 0 <= c < COLS and board[r][c] == side:
            count += 1  # Increment count if piece matches
        else:
            break  # Stop checking if the line is broken
    return count == WIN  # Return whether the count meets the winning condition

def is_over(board):
    # Check if the game is over (either player has won or the board is full)
    if any(is_winner(board, side) for side in ["X", "O"]):  # Check for wins
        return True  
    return all(board[0][col] != " " for col in range(COLS))  # Check for a full board

def parse_move(movestr):
    # Convert the move string input into an integer
    return int(movestr)

def simulate(pos, move, side):
    # Simulate a game from the current position after making a move
    board_copy = [row[:] for row in pos["board"]]  # Create a copy of the board
    make_move(board_copy, move, side)  # Make the move for the current side
    current_side = "O" if side == "X" else "X"  # Switch to the opponent

    # Continue the game until it is over
    while not is_over(board_copy):
        legal_moves = moves(board_copy)  # Get legal moves for the current side
        if not legal_moves:
            break  # Break if there are no legal moves
        make_move(board_copy, random.choice(legal_moves), current_side)  # Randomly make a move
        current_side = "O" if current_side == "X" else "X"  # Switch sides

    # Determine the result of the simulation
    if is_winner(board_copy, side):
        return "WIN"  # Current side wins
    elif is_winner(board_copy, "O" if side == "X" else "X"):
        return "LOSE"  # Opponent wins
    else:
        return "DRAW"  # No winner, it's a draw

def pure_mc(pos, N=200):
    # Perform Monte Carlo simulations to find the best move
    my_side = pos["to_move"]  # Get the side that is currently to move
    initial_moves = moves(pos["board"])  # Get the list of possible moves
    win_counts = dict((move, 0) for move in initial_moves)  # Initialize win counts for each move

    # Simulate each initial move N times
    for move in initial_moves:
        for _ in range(N):
            res = simulate(pos, move, my_side)  # Simulate the game
            if res == "WIN":
                win_counts[move] += 1  # Increment win count for winning move
            elif res == "DRAW":
                win_counts[move] += 0.5  # Increment for draw

    # Find the move with the highest win count
    best_move = max(win_counts, key=win_counts.get)
    return best_move, win_counts  # Return the best move and win counts

def save_results_to_file(pos, win_counts):
    # Define the file name and path
    file_name = "monte_carlo_results.txt"  # Name of the results file
    current_directory = os.path.dirname(os.path.abspath(__file__))  # Get current directory
    file_path = os.path.join(current_directory, file_name)  # Full path to the file

    # Open the file in append mode
    with open(file_path, "a") as file:
        # Save the current board position in the desired format
        file.write("Position:\n")
        for row in pos["board"]:
            file.write("| " + " | ".join(row) + " |\n")  # Write each row of the board
        file.write("  0   1   2   3   4   5   6\n")  # Write column labels

        # Save available moves and their winning percentages
        file.write("\nLegal Moves:\n")
        file.write(str(moves(pos["board"])) + "\n")  # Write legal moves
        
        file.write("\nWinning Percentages:\n")  # Start winning percentages section
        for move, wins in win_counts.items():
            percentage = (wins / 200) * 100  # Calculate win percentage
            file.write(f"Move {move}: {percentage:.2f}%\n")  # Write the percentage

        # Add a separator for clarity between different moves/games
        file.write("\n" + "="*30 + "\n")

def play_game():
    # Main function to play the Connect 4 game
    board = create_board()  # Initialize the game board
    pos = {"board": board, "to_move": "X"}  # Set the starting position

    playing = True  # Flag to control the game loop
    while playing:
        dump_pos(board)  # Display the current board position
        if pos["to_move"] == "X":  # Player's turn
            valid_move = False
            while not valid_move:  # Ensure a valid move is made
                movestr = input("Your move (0-6)? ")  # Prompt for player input
                if movestr.isdigit():  # Check if input is a digit
                    move = int(movestr)  # Convert input to an integer
                    if move in moves(pos["board"]):  # Validate the move
                        valid_move = True  # Move is valid
                    else:
                        print("Invalid move. Please choose a column that is not full.")  # Error message
                else:
                    print("Please enter a number between 0 and 6.")  # Error message for non-digit input
        else:  # Computer's turn
            move, win_counts = pure_mc(pos)  # Use Monte Carlo to determine the best move
            print(f"Computer's move: {move}")  # Display computer's move
            save_results_to_file(pos, win_counts)  # Save the results to a file

        pos["board"] = make_move(board, move, pos["to_move"])  # Update the board with the move

        if is_over(pos["board"]):  # Check if the game is over after the move
            dump_pos(board)  # Display the final board position
            print("Game over!")  # Indicate the end of the game
            playing = False  # Exit the game loop
        else:
            pos["to_move"] = "O" if pos["to_move"] == "X" else "X"  # Switch to the other player

if __name__ == "__main__": 
    play_game()  
