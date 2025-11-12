"""
TASK 3: NumPy Operations & Performance
Theme: Enemy Battle System

Import this module in jupyter-console:
>>> from task_03_operations import *
>>> showcase_part1()
>>> practice_part1()
"""

import numpy as np
import time


# ============================================================================
# PART 1: Performance - Loops vs NumPy
# ============================================================================

#Try to understand what is going on here
#You can add print statemnts to see what each variable is at every points
def showcase_part1():
    """Shows why NumPy is MUCH faster than loops"""
    enemy_hp = np.random.randint(50, 200, size=1_000_000)
    damage = 25

    print(f"Damaging {len(enemy_hp)} enemies by {damage} HP")
    print()

    hp_copy = enemy_hp.copy()
    start = time.time()
    for i in range(len(hp_copy)):
        hp_copy[i] = hp_copy[i] - damage
    loop_time = time.time() - start
    print(f"Loop method: {loop_time:.6f} seconds")

    hp_copy = enemy_hp.copy()
    start = time.time()
    hp_copy = hp_copy - damage
    numpy_time = time.time() - start
    print(f"NumPy method: {numpy_time:.6f} seconds")

    print(f"\nNumPy is {loop_time/numpy_time:.1f}x faster!")


def practice_part1():
    """TODO: Multiply all enemy healths by 1.5 using NumPy (no loop!)"""
    enemy_hp = np.array([100, 150, 80, 200, 120])
    # Your code here: multiply the entire array by 1.5
    pass


# ============================================================================
# PART 2: Boolean Indexing
# ============================================================================

def showcase_part2():
    """Shows boolean indexing - filtering with conditions"""
    hp = np.array([100, 25, 150, 10, 200, 5, 120, 30])
    print("Enemy HP:", hp)
    print()

    alive_mask = hp > 50
    print("Alive? (HP > 50):", alive_mask)
    print("Alive enemies:", hp[alive_mask])
    print()

    print("One-liner - enemies with HP <= 50:")
    print(hp[hp <= 50])
    print()

    print("Strong enemies (HP >= 150):")
    print(hp[hp >= 150])
    print()

    print("Number of alive enemies:")
    print(np.sum(hp > 50))


def practice_part2():
    """TODO: Return all scores above 1000 from high_scores"""
    high_scores = np.array([850, 1200, 450, 1500, 920, 1100, 780])
    # Your code here: filter scores > 1000
    pass


# ============================================================================
# PART 4: Array-to-Array Operations
# ============================================================================

def showcase_part4():
    """Shows operations between two arrays"""
    team1_hp = np.array([100, 150, 80])
    team2_hp = np.array([120, 130, 90])

    print("Team 1 HP:", team1_hp)
    print("Team 2 HP:", team2_hp)
    print()

    print("Total HP (team1 + team2):")
    print(team1_hp + team2_hp)
    print()

    print("HP difference (team2 - team1):")
    print(team2_hp - team1_hp)
    print()

    damage_mult = np.array([1.5, 2.0, 1.2])
    print("Damage multipliers:", damage_mult)
    print("Team 1 HP with multiplier:")
    print(team1_hp * damage_mult)


def practice_part4():
    """TODO: Add player_attack and bonus_attack, then multiply by weapon_mult"""
    player_attack = np.array([25, 30, 20])
    bonus_attack = np.array([5, 10, 8])
    weapon_mult = np.array([1.5, 1.8, 1.3])
    pass

