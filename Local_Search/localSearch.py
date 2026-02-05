import random
import matplotlib.pyplot as plt
import numpy as np
import time

class NQPosition:
    def __init__(self, N):
        self.N = N
        # Randomly place one queen in each column
        self.board = [random.randint(0, N - 1) for _ in range(N)]

    def value(self):
        # Count the number of pairs of queens that are in conflict (rows, and diagonals)
        conflicts = 0
        for i in range(self.N):
            for j in range(i + 1, self.N):
                # Same row or diagonal conflict
                if self.board[i] == self.board[j]:  # Same row conflict
                    conflicts += 1
                elif abs(self.board[i] - self.board[j]) == abs(i - j):  # Diagonal conflict
                    conflicts += 1
        return conflicts

    def make_move(self, move):
        # Apply the move: move queen in column 'move[0]' to row 'move[1]'
        col, new_row = move
        self.board[col] = new_row

    def best_move(self):
        # Find the best move that minimizes conflicts
        current_value = self.value()
        best_move = None
        best_value = current_value

        # Check all possible moves for each column
        for col in range(self.N):
            original_row = self.board[col]
            for row in range(self.N):
                if row != original_row:
                    # Try moving queen in 'col' to 'row'
                    self.board[col] = row
                    new_value = self.value()
                    if new_value < best_value:
                        best_value = new_value
                        best_move = (col, row)
            # Restore original row after trying all moves for this column
            self.board[col] = original_row

        return best_move, best_value


def hill_climbing(pos):
    curr_value = pos.value()
    steps = 0

    while curr_value > 0:  # Continue until there are no conflicts
        move, new_value = pos.best_move()
        if new_value >= curr_value:
            # No improvement, return the current position
            return pos, curr_value, steps
        else:
            # Make the best move and continue
            pos.make_move(move)
            curr_value = new_value
            steps += 1

    return pos, curr_value, steps

def random_restart_hill_climbing(n, max_attempts=40):
    # Perform hill climbing with random restarts and measure the time taken.
    start_time = time.time()  # Start measuring time

    for attempt in range(max_attempts):
        pos = NQPosition(n)
        initial_board = pos.board.copy()  # Save a copy of the initial board for visualization
        initial_conflicts = pos.value()  # Capture initial conflicts
        best_pos, best_value, steps = hill_climbing(pos)

        if best_value == 0:
            # Solution found, print and return
            end_time = time.time()  # End time measurement
            elapsed_time = end_time - start_time

            print(f"Solution found in {steps} steps on attempt {attempt + 1}:")
            print(f"Initial conflicts: {initial_conflicts}")  # Print initial conflicts
            print(f"Final conflicts: {best_value}")  # Print final conflicts
            visualize_boards(initial_board, best_pos.board)  # Pass initial and final configurations
            print(f"Time taken: {elapsed_time:.4f} seconds")
            return best_pos

    # No solution found after max_attempts
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Failed to find a solution after {max_attempts} attempts.")
    print(f"Time taken: {elapsed_time:.4f} seconds")
    return None

def visualize_boards(initial_board, final_board):
    N = len(initial_board)
    # Create a figure with two subplots for "algne" and "loplik"
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    
    # Create a gray and white chessboard pattern
    chessboard1 = np.zeros((N, N))
    chessboard2 = np.zeros((N, N))

    for row in range(N):
        for col in range(N):
            if (row + col) % 2 == 0:
                chessboard1[row, col] = 0.9  # White
                chessboard2[row, col] = 0.9  # White
            else:
                chessboard1[row, col] = 0.5  # Gray
                chessboard2[row, col] = 0.5  # Gray

    # Plot the initial board ("algne")
    axes[0].imshow(chessboard1, cmap='gray', vmin=0, vmax=1)
    for col, row in enumerate(initial_board):
        axes[0].text(col, row, 'Q', ha='center', va='center', color='black', fontsize=16, fontweight='bold')
    axes[0].set_xticks(np.arange(N))
    axes[0].set_yticks(np.arange(N))
    axes[0].set_xticklabels([])
    axes[0].set_yticklabels([])
    axes[0].set_title('Algne')

    # Plot the final board ("loplik")
    axes[1].imshow(chessboard2, cmap='gray', vmin=0, vmax=1)
    for col, row in enumerate(final_board):
        axes[1].text(col, row, 'Q', ha='center', va='center', color='black', fontsize=16, fontweight='bold')
    axes[1].set_xticks(np.arange(N))
    axes[1].set_yticks(np.arange(N))
    axes[1].set_xticklabels([])
    axes[1].set_yticklabels([])
    axes[1].set_title('Loplik')

    plt.show()

# Run random restart hill climbing on chosen size
random_restart_hill_climbing(8)
