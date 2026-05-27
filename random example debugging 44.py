import numpy as np
import pygame
import random
import sys
# For efficient array operations

def initialize_grid(rows, cols, initial_pattern=None):
    # Create a grid, potentially with a starting pattern
    if initial_pattern:
        # Load or apply the pattern
        pass
    else:
        # Randomly initialize some cells
        grid = np.random.randint(0, 2, size=(rows, cols))
    return grid

def count_neighbors(grid, r, c):
    # Count live neighbors for cell at (r, c)
    rows, cols = grid.shape
    live_neighbors = 0
    for i in range(-1, 2):
        for j in range(-1, 2):
            if i == 0 and j == 0:
                continue # Don't count the cell itself
            neighbor_r, neighbor_c = r + i, c + j
            if 0 <= neighbor_r < rows and 0 <= neighbor_c < cols:
                live_neighbors += grid[neighbor_r, neighbor_c]
    return live_neighbors

def update_grid(current_grid):
    # Create a new grid for the next generation
    rows, cols = current_grid.shape
    next_grid = np.zeros((rows, cols), dtype=int)

    for r in range(rows):
        for c in range(cols):
            neighbors = count_neighbors(current_grid, r, c)
            if current_grid[r, c] == 1: # Live cell
                if neighbors < 2 or neighbors > 3:
                    next_grid[r, c] = 0 # Dies
                else:
                    next_grid[r, c] = 1 # Survives
            else: # Dead cell
                if neighbors == 3:
                    next_grid[r, c] = 1 # Becomes alive (born)
    return next_grid

def simulate_game_of_life(rows, cols, generations, initial_pattern=None):
    grid = initialize_grid(rows, cols, initial_pattern)

    for gen in range(generations):
         #Display or visualize the current grid
         print_grid(grid) # For console output
         draw_grid_pygame(grid) # For graphical output

         grid = update_grid(grid)
        # Optional: Add a delay to control simulation speed

# Main execution
    if __name__ == "__main__":
        simulate_game_of_life(20, 40, 100)