"""
TASK 1: Introduction to NumPy Arrays
Theme: Retro Arcade High Scores & Player Stats

Import this module in jupyter-console:
>>> from task_01_intro import *
>>> showcase_part1()
>>> practice_part1()
"""

import numpy as np


# ============================================================================
# PART 1: Array Creation & Basic Access
# ============================================================================

def showcase_part1():
    """Shows how to create arrays and access elements"""
    high_scores = np.array([850, 1200, 450, 920, 1500])
    print("High scores:", high_scores)
    print("First score (index 0):", high_scores[0])
    print("Third score (index 2):", high_scores[2])
    print("All score after the seconsd", high_scores[2:])


def practice_part1():
    """TODO: Print the second and last high scores"""
    high_scores = np.array([850, 1200, 450, 920, 1500])
    pass


# ============================================================================
# PART 2: Array Properties
# ============================================================================

def showcase_part2():
    """Shows array properties: shape, size, ndim"""
    scores = np.array([100, 200, 150, 300])
    print("Scores:", scores)
    print("Shape:", scores.shape)
    print("Size:", scores.size)
    print("Dimensions:", scores.ndim)
    print("hint: ", np.ones(scores.shape))


def practice_part2(arr):
    """TODO: Create a array of the same size like the input with only 0"""
    pass


# ============================================================================
# PART 3: 2D Arrays - Creation & Access
# ============================================================================

def showcase_part3():
    """Shows 2D arrays - player stats [HP, Attack, Defense]"""
    player_stats = np.array([
        [100, 25, 10],
        [80, 30, 8],
        [120, 20, 15]
    ])
    print("Player stats:")
    print(player_stats)
    print()
    print("Player 1 HP (row 0, col 0):", player_stats[0, 0])
    print("Player 2 Defense (row 1, col 2):", player_stats[1, 2])


def practice_part3():
    """TODO: Print all Defense stats for all players"""
    player_stats = np.array([
        [100, 25, 10],
        [80, 30, 8],
        [120, 20, 15]
    ])
    # this can be done in 1 row
    pass

# ============================================================================
# PART 4: Modifying Elements
# ============================================================================

def showcase_part4():
    """Shows how to modify array elements"""
    health = np.array([100, 80, 120])
    print("Original health:", health)
    health[0] = 50
    print("After taking damage:", health)


def practice_part4(arr):
    """TODO: Reduce health by 10 for the last 2 entries"""
    pass
