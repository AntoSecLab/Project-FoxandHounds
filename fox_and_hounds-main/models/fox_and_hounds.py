from models.gameboard import Gameboard
from models.hound import Hound
from models.fox import Fox

class FoxAndHounds:
    @property
    def gameboard(self) -> Gameboard:
        """ The gameboard for the Fox and Hounds game. """
        return self._gameboard
    
    @gameboard.setter
    def gameboard(self, gameboard: Gameboard) -> None:
        self._gameboard = gameboard

    @property
    def fox(self) -> Fox:
        """ The fox piece in the game. """
        return self._fox
    
    @fox.setter
    def fox(self, fox: Fox) -> None:
        self._fox = fox

    @property
    def hounds(self) -> list[Hound]:
        """ List of hound pieces in the game. """
        return self._hounds
    
    @hounds.setter
    def hounds(self, hounds: list[Hound]) -> None:
        self._hounds = hounds

    def __init__(self, size: int = 8) -> None:
        self.gameboard = Gameboard(size)
        
        self.hounds = []
        # Initalize fox and hounds at their starting positions
        for row in range(self.gameboard.size):
            for column in range(self.gameboard.size):
                if self.gameboard.board[row][column] == -1:
                    self.fox = Fox(row, column)
                elif self.gameboard.board[row][column] > 0:
                    self.hounds.append(Hound(row, column))

    def fox_and_hounds(self) -> None:
        """ Main game loop for Fox and Hounds. """
        self.gameboard.display()

        game_over = False
        while not game_over:
            # Fox' turn to move
            if self.fox.can_move(self.gameboard):
                print("Fox to move :")
                self.fox.move(self.gameboard)
            else:
                print("Hounds win")
                game_over = True
                continue

            self.gameboard.display()

            # Check if the fox has won
            if self.fox.win():  
                print("Fox wins")
                game_over = True
                continue

            # Check if any hound can move
            if not any(hound.can_move(self.gameboard) for hound in self.hounds):
                print("Fox wins")
                game_over = True
                continue

            # Hounds' turn to move
            valid_hound = False
            while not valid_hound:
                hound_index = int(input("Choose a hound : "))
                if 1 <= hound_index <= len(self.hounds):
                    hound = self.hounds[hound_index - 1]
                    if hound.can_move(self.gameboard):
                        print(f"Hound n°{hound_index} to move :")
                        hound.move(self.gameboard)
                        valid_hound = True

            self.gameboard.display()
