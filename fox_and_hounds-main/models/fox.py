from models.gameboard import Gameboard
from models.hound import Hound

class Fox(Hound):
    def __init__(self, row_pos: int = 0, col_pos: int = 0) -> None:
        super().__init__(row_pos, col_pos)

    def can_move_to(self, gameboard: Gameboard, new_row: int, new_col: int) -> bool:
        """ Check if the fox can move to the specified position on the gameboard. """
        # Check if the new position is within the bounds of the gameboard
        if 0 <= new_row < gameboard.size and 0 <= new_col < gameboard.size:
            # Check if the target position is empty
            if gameboard.board[new_row][new_col] == 0:
                # Foxes can only move diagonally up and down the board
                if abs(new_row - self.row_pos) == 1 and abs(new_col - self.col_pos) == 1:
                    return True
        return False
    
    def can_move(self, gameboard: Gameboard) -> bool:
        """ Return True if there is a valid move for the fox on the gameboard, False otherwise. """
        return (self.can_move_to(gameboard, self.row_pos - 1, self.col_pos - 1) or
                self.can_move_to(gameboard, self.row_pos - 1, self.col_pos + 1) or
                self.can_move_to(gameboard, self.row_pos + 1, self.col_pos - 1) or
                self.can_move_to(gameboard, self.row_pos + 1, self.col_pos + 1))

    def win(self) -> bool:
        """ Return True if the fox has reached the top row of the gameboard, False otherwise. """
        return self.row_pos == 0