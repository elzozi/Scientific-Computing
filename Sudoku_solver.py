class Board:
    def __init__(self, board): # Takes in the board to be solved in rows and columns
        self.board = board

    def __str__(self): # string representation of the board. Here the zeroes in the board are replaced with '*'
        board_str = ''
        for row in self.board:
            row_str = [str(i) if i else '*' for i in row]
            board_str += ' '.join(row_str)
            board_str += '\n'
        return board_str

    def find_empty_cell(self): # This method finds the empty cells to be solved. It goes row by row and returns a tuple of the row and column for each unsolved cell.
        for row, contents in enumerate(self.board):
            try:
                col = contents.index(0)
                return row, col
            except ValueError:
                pass
        return None

    def valid_in_row(self, row, num): # This method is called when trying to solve a cell. It checks if a particular number is not repeated in the row.
        return num not in self.board[row]

    def valid_in_col(self, col, num): # This method checks if a particular number is not repeated in a column.
        return all(self.board[row][col] != num for row in range(9)) # returns True if num is not equal to any num in a column.

    def valid_in_square(self, row, col, num): # This method checks if a number is within the 3x3 square
        row_start = (row // 3) * 3 # to determine the row number for the start of the square
        col_start = (col // 3) * 3 # to determine the col number for the top of the square
        for row_no in range(row_start, row_start + 3): # each square start and end is a multiple of 3 so we add 3 to obtain the range end (which is not inclusive in the loop)
            for col_no in range(col_start, col_start + 3): # similarly but for the column
                if self.board[row_no][col_no] == num: # compares the number for each row and column and returns false if they are equal
                    return False
        return True

    def is_valid(self, empty, num): # This method checks all the valid methods and returns True if all the methods return True
        row, col = empty # it receives the row and column index from the find_empty_cell method.
        valid_in_row = self.valid_in_row(row, num)
        valid_in_col = self.valid_in_col(col, num)
        valid_in_square = self.valid_in_square(row, col, num)
        return all([valid_in_row, valid_in_col, valid_in_square])

    def solver(self): # This method solves the puzzle by taking a guess (looping through 1 - 9) and checking if it can solve the puzzle for every empty cell.
        if (next_empty := self.find_empty_cell()) is None: # if next_empty = self.find_empty_cell is None then it returns True meaning the puzzle is solved as there are no empty cells
            return True
        for guess in range(1, 10): # loops through the numbers 1 - 9 as guesses
            if self.is_valid(next_empty, guess): # checks if they are valid in that empty cell
                row, col = next_empty
                self.board[row][col] = guess # places the number in that cell
                if self.solver(): # checks if the puzzle is solved or not. The solver is a recursive call meaning it keeps calling itself in an infinite nested call until it cannot solve with that guess and returns false.
                    return True # if solved it returns True
                self.board[row][col] = 0 # if false is returned, it reinitialises that cell back to zero and tries another guess.
        return False

def solve_sudoku(board): # this function implements all the necessary methods from the class to solve the puzzle. It takes the puzzle and passes it to the class.
    gameboard = Board(board) # the instance of the class gameboard is created.
    print(f'Puzzle to solve:\n{gameboard}') # it prints the board which is a string representation from the __repr__ method.
    if gameboard.solver(): # it calls the method solver() and if it returns true, the result is displayed, if false the puzzle is unsolvable
        print(f'Solved puzzle:\n{gameboard}')
    else:
        print('The provided puzzle is unsolvable.')
    return gameboard

puzzle = [
  [0, 7, 0, 0, 4, 6, 3, 2, 0],
  [0, 6, 0, 0, 3, 7, 0, 9, 0],
  [3, 0, 5, 0, 2, 8, 7, 6, 0],
  [1, 2, 8, 3, 5, 9, 6, 4, 7],
  [4, 3, 6, 2, 7, 1, 0, 0, 9],
  [0, 0, 0, 6, 8, 4, 2, 1, 3],
  [0, 0, 0, 8, 1, 2, 9, 0, 6],
  [6, 8, 0, 4, 9, 3, 0, 0, 0],
  [0, 0, 0, 7, 6, 5, 6, 0, 0]
]

solve_sudoku(puzzle)