from models.fox_and_hounds import FoxAndHounds

def main() -> None:
    size = int(input("Size of the board (natural number): "))

    game = FoxAndHounds(size)
    game.fox_and_hounds()

    return

if __name__ == "__main__":
    main()