from models.gameboard import Gameboard

class Hound:
    @property
    def row_pos(self) -> int:
        """ Row position of the hound on the gameboard. """
        return self._row_pos
    
    @row_pos.setter
    def row_pos(self, row_pos: int) -> None:
        self._row_pos = row_pos

    @property
    def col_pos(self) -> int:
        """ Column position of the hound on the gameboard. """
        return self._col_pos
    
    @col_pos.setter
    def col_pos(self, col_pos: int) -> None:
        self._col_pos = col_pos

    def __init__(self, row_pos: int = 0, col_pos: int = 0) -> None:
        self.row_pos = row_pos
        self.col_pos = col_pos

    def can_move_to(self, gameboard: Gameboard, new_row: int, new_col: int) -> bool:
        """ Check if the hound can move to the specified position on the gameboard. """
        # Check if the new position is within the bounds of the gameboard
        if 0 <= new_row < gameboard.size and 0 <= new_col < gameboard.size:
            # Check if the target position is empty
            if gameboard.board[new_row][new_col] == 0:
                # Hounds can only move diagonally down the board
                if new_row == self.row_pos + 1 and abs(new_col - self.col_pos) == 1:
                    return True
        return False
    
    def move(self, gameboard: Gameboard) -> None:
        """ Move the hound to a new position on the gameboard. """
        new_row = -1
        new_col = -1
        valid_move = False

        while not valid_move:
            new_row = int(input("Which row    : ")) - 1
            new_col = int(input("Which column : ")) - 1

            valid_move = self.can_move_to(gameboard, new_row, new_col)

        # Update the gameboard and the hound positions when the move is valid
        gameboard.board[new_row][new_col] = gameboard.board[self.row_pos][self.col_pos]
        gameboard.board[self.row_pos][self.col_pos] = 0
        self.row_pos = new_row
        self.col_pos = new_col

    def can_move(self, gameboard: Gameboard) -> bool:
        """ Return True if there is a valid move for the hound on the gameboard, False otherwise. """
        return (self.can_move_to(gameboard, self.row_pos + 1, self.col_pos - 1) or
                self.can_move_to(gameboard, self.row_pos + 1, self.col_pos + 1))