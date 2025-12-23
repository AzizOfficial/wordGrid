"""
    File: word_search.py
    Author: Abdulaziz Mubarak
    Course: CSC 120, Fall 2024
    Purpose: This program reads a grid
    and a word file, then checks if there
    are any valid words in grid using word file.
    This program reads vertically, horizontally, 
    and diagnally. Then, prints the valid words.
"""
        

def get_word_list(filename):
    """reads a word file to check for words
  
    Parameters: filename: a file 
  
    Returns: list_of_words: a list of words
    """
    # empty list 
    list_of_words = []
    # opens file in read mode
    f = open(filename, 'r')
    # for each line
    for line in f:
        # strips newspaces
        word = line.strip()
        # adds words to empty list
        list_of_words.append(word)
    # closes file
    f.close()
    return list_of_words

def read_letters_files(filename):
    """Reads a file to create the grid
  
    Parameters: filename: a file 
  
    Returns: l: the grid
    """
    # empty list
    l = []
    # opens file in read mode
    file = open(filename, 'r')
    # for each char in list of lines
    for f in file:
        # adds to empty list
        l.append(f.strip().split())
    # closes file
    file.close()
    return l

def read_hori(letters_grid, word_list):
    """Reads the grid horizontally, from R-L and L-R
  
    Parameters: letters_grid: grid of letters
                word_list: a list of words to check from
  
    Returns: legal_words: a list of valid/checked words
    """
    # empty list
    legal_words = []
    # minimum word length
    min_len = 3

# from L-R
    # for each list in grid
    for row in letters_grid:
        # for each element in inner list
        for index in range(len(row)):
            # empty string
            word = ""
            # repeat all possible words beginning with letter
            for e in range(index, len(row)):
                # add letter at index of row
                word += row[e]
                # checks if word meets minimum requirement
                if len(word) >= min_len:
                    # checks if word is in word_list
                    if word in word_list:
                        # adds to legal_words list
                        legal_words.append(word)

# from R-L
    # for each list in grid
    for row in letters_grid:
        # index starts from the right of grid
        index = len(row) -1 
        # checks if it reached the left end
        while index > -1:
            # empty string
            word = ""
            # for each element in inner list from right to left
            for e in range(index, -1, -1):
                # add letter to word
                word += row[e]
                # checks if word is greater than 3
                if len(word) >= min_len:
                    # checks if word is in word_list
                    if word in word_list:
                        # adds to legal_words list
                        legal_words.append(word)
            # index down
            index -= 1
    return legal_words

def read_vert(letters_grid, word_list):
    """Reads the grid vertically, from Up-Down and Down-Up
  
    Parameters: letters_grid: grid of letters
                word_list: a list of words to check from
  
    Returns: legal_words: a list of valid/checked words
    """
    # list of legal words
    legal_words = []
    # minimum length of word
    min_len = 3

    # Up-Down
   
    # for each column in each inner list of grid
    for column in range(len(letters_grid)):
        # for each row in grid
        for row in range(len(letters_grid)):
            # empty string
            word = ""
            # for each index of each row in grid
            for each in range(row, len(letters_grid)):
                # add letter of each index of each row
                word += letters_grid[each][column]
                # checks if the word is greater than 3
                if len(word) >= min_len:
                    # checks if the word is in word_list
                    if word in word_list:
                        # adds to legal_words list
                        legal_words.append(word)
    
    # Down-Up
    # repeat based on the count of columns
    for column in range(len(letters_grid)):
        # set the starting index to the end
        index = len(letters_grid) - 1
        # for each row in grid starting from the right
        for e in range(index, -1, -1):
            # empty string
            word = ""
            # for each element in row from the right
            for row in range(e, -1, -1):
                    # add contents to word
                    word += letters_grid[row][column]
                    # check if length of word meets requirements
                    if len(word) >= min_len:
                        # check if word is in word_list
                        if word in word_list:
                            # add to list
                            legal_words.append(word)
    return legal_words

def read_diag(letters_grid, word_list):
    """Reads the grid diagnally, from top-left to bottom right
  
    Parameters: letters_grid: grid of letters
                word_list: a list of words to check from
  
    Returns: legal_words: a list of valid/checked words
    """
    # list of legal words
    legal_words = []
    # minimum length requirement
    min_len = 3
    # repeat for each list in grid
    for list in range(len(letters_grid)):
        # repeat for each column of list
        for col in range(len(letters_grid[list])):
            # empty string
            word = ""
            # column offset variable
            column_offset = col
            # row offset variable
            row_offset = list
            # repeat as long as row and column is within 
            # bounds
            while row_offset < len(letters_grid) and \
                column_offset < len(letters_grid[row_offset]):
                # add contents
                word += letters_grid[row_offset][column_offset]
                # check if length of word meets requirements
                if len(word) >= min_len:
                    # check if word is in word_list
                    if word in word_list:   
                        # add to legal_words list 
                        legal_words.append(word)
                # move one row
                row_offset += 1
                # move one column
                column_offset += 1

    return legal_words

def main():
    """calls all functions and creates necessary
    variables to add all words found into one list
    then prints words in a specified manner
  
    Parameters: None
  
    Returns: prints all words found
    """
    # save word_list
    word_list = get_word_list(input())
    # save grid
    letters_grid = read_letters_files(input())
    # add all words found into a variable
    hori_words = read_hori(letters_grid, word_list)
    vert_words = read_vert(letters_grid, word_list)
    diag_words = read_diag(letters_grid, word_list)
    # list for all words found
    all_words = []
    # add words found for each function
    all_words += hori_words
    all_words += vert_words
    all_words += diag_words
    # sort alphabetically
    all_words = sorted(all_words)
    # print each word
    for word in all_words:
        print(word)
    # end with a newline
    print()
    
main()