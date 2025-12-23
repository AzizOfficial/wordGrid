"""
    File: word_grid.py
    Author: Abdulaziz Mubarak
    Course: CSC 120, Fall 2024
    Purpose: This program takes two inputs which 
    indicates the grid size and seed value. Then, 
    it prints out a grid of characters based on the
    inputs.
"""

import random

def init():
    """
    This function takes the two
    inputs from the user and saves
    the values

    Parameters: None

    Returns: 
        grid_size = integer variable
    """
    # input for grid_size
    grid_size = int(input())
    # input for seed_value
    seed_value = input()
    random.seed(seed_value)
    return grid_size


def make_grid(grid_size):
    """
    This function creates a 2d list
    called grid based on the variable
    "grid_size" 

    Parameters: grid_size: a integer variable

    Returns: 
        grid = 2d list of characters
    """
    # 2d list
    grid = []
    # for each element in grid
    for i in range(grid_size):
        # create a new list
        inner = []
        # for each element in list
        for j in range(grid_size):
            # append a random char
            inner.append(chr(random.randint(97, 122))) 
        # append list to 2d list
        grid.append(inner)
    return grid

def print_grid(grid):
    """
    This function prints out 
    the 2d grid of characters

    Parameters: grid: 2d list

    Returns: 
        printed grid of 2d list
        of characters
    """
    # for each list in grid
    for i in grid:
        # joins each element of grid
        # with a ","
        print(",".join(i))

def main():
    """
    This function takes all
    functions and calls them

    Parameters: None

    Returns: 
        runs all functions
    """
    # saves output of init()
    grid_size = init()
    # saves output of make_grid(grid_size)
    grid = make_grid(grid_size)
    # prints grid
    print_grid(grid)

# calls all functions
main()
