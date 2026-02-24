class Gameboard:
    # This property acts as a private attribute. 
    # Now, we can add validation or logic if needed. 
    # These decorators define getter (@property) and setter (@size.setter) for self._size and prevent accessing it directly.
    # We'll use them for the rest of the project.
    @property
    def size(self) -> int:
        """ Size of the gameboard. """
        return self._size
    
    @size.setter
    def size(self, size: int) -> None:
        self._size = size
    
    @property
    def board(self) -> list[int]:
        """ 2D integer list representing the gameboard. """
        return self._board
    
    @board.setter
    def board(self, board: list[int]) -> None:
        self._board = board

    def __init__(self, size: int = 8) -> None:
        if size % 4 != 0:
            self.size = (size // 4 + 1) * 4
        else:
            self.size = size

        self.board = [[0 for _ in range(self.size)] for _ in range(self.size)]
        
        self.board[self.size - 1][self.size // 2] = -1

        for i in range(1, self.size // 2 + 1):
            self.board[0][i * 2 - 1] = i

    def display(self) -> None:
        """ Display the gameboard in the console. """
        print()
        for row in self.board:
            for value in row:
                if value == 0:
                    print(". ", end="")
                elif value == -1:
                    print("F ", end="")
                else:
                    print(value, end=" ")
            print()
        print()