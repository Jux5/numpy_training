"""
TASK 2: Array Slicing Master
Theme: 8x8 Retro Game Grid

Grid legend: 0=Empty, 1=Wall, 2=Coin, 3=Player

Import this module in jupyter-console:
>>> from task_02_slicing import *
>>> showcase_part1()
>>> practice_part1()
"""

import numpy as np

GAME_GRID = np.array([
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 2, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 2, 1],
    [1, 2, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 2, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 3, 1],
    [1, 2, 0, 0, 0, 1, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1]
])


# ============================================================================
# PART 1: Slicing Rows and Columns
# ============================================================================

def showcase_part1():
    """Shows MANY examples of slicing rows and columns"""
    print("Grid shape:", GAME_GRID.shape)
    print()

    print("Row 0 (first row):")
    print(GAME_GRID[0, :])
    print()

    print("Row 1 (second row):")
    print(GAME_GRID[1, :])
    print()

    print("Row -1 (same as row 7):")
    print(GAME_GRID[-1, :])
    print()

    print("Column 0 (first column):")
    print(GAME_GRID[:, 0])
    print()

    print("Column 7 (last column):")
    print(GAME_GRID[:, 7])
    print()

    print("Entire grid (all rows, all columns):")
    print(GAME_GRID[:, :])


def practice_part1():
    """TODO: Print row 3 and column 6 from GAME_GRID"""
    # Your code here: slice row 3 and column 6
    pass


# ============================================================================
# PART 2: Range Slicing
# ============================================================================

def showcase_part2():
    """Shows range slicing - start:end"""
    print("Rows 0 to 2 (first 3 rows), all columns:")
    print(GAME_GRID[0:3, :])
    print()

    print("All rows, columns 0 to 3 (first 4 columns):")
    print(GAME_GRID[:, 0:4])
    print()

    print("Rows 1 to 6, columns 2 to 5:")
    print(GAME_GRID[1:6, 2:6])


def practice_part2():
    """TODO: Print rows 4-6 (inclusive) with columns 1-4 (inclusive)"""
    # Your code here: remember end index is exclusive
    pass


# ============================================================================
# PART 3: Extracting Regions (Quadrants, Corners)
# ============================================================================

def showcase_part3():
    """Shows extracting specific regions from the grid"""
    print("Top-left 4x4 quadrant:")
    print(GAME_GRID[0:4, 0:4])
    print()

   print("Same using shorthand [:4, :4]:")
    print(GAME_GRID[:4, :4])
    print()
    print("Middle 4x4 section (rows 2-5, cols 2-5):")
    print(GAME_GRID[2:6, 2:6])


def practice_part3():
    """TODO: Print the center 2x2 region (rows 3-4, cols 3-4)"""
    # Your code here
    pass


# ============================================================================
# PART 4: Step Slicing (Every Nth element)
# ============================================================================

def showcase_part4():
    """Shows step slicing - start:end:step"""
    print("Every other row (step=2):")
    print(GAME_GRID[::2, :])
    print()

    print("Every other column:")
    print(GAME_GRID[:, ::2])
    print()

    print("Every other row AND column (creates 4x4 from 8x8):")
    print(GAME_GRID[::2, ::2])
    print()

    print("Reverse all rows (flip vertical):")
    print(GAME_GRID[::-1, :])
    print()

def practice_part4():
    """TODO: Return every 3rd column from GAME_GRID"""
    # Your code here: use step=3 for columns
    pass


