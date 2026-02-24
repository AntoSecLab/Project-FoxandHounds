# Fox and Hounds
## pALGO1 - Mini-Projet
*Robinson Fostier, Anthony Guarin*

---

## Sommaire

- Architecture du projet
    - main\.py
    - gameboard\.py
    - hound\.py
    - fox\.py
    - fox_and_hounds\.py
- Points importants
    - Logique de jeu
    - Encapsulation
    - Héritage
- Scénarios classiques et cas particuliers
    - Partie complète : victoire des Hounds
    - Victoire du Fox : cas n°1
    - Victoire du Fox : cas n°2
    - Gestion des IndexError
    - Déplacement impossible
    - Case occupée
    - Création du plateau
- Extensions possibles
    - Intégration dans une collection
    - Graphical User Interface

---

## Architecture du projet

- ### main\.py

    Le corps du programme. Ce fichier contient la fonction principale, mais la quasi-totalité de la logique de jeu se situe dans les classes, définies dans des fichiers séparés de main\.py.

- ### gameboard\.py

    Contient la classe Gameboard.
    <br>

    ```python
    class Gameboard:
        @property
        def size(self) -> int:
            ...

        @property
        def board(self) -> list[int]:
            ...

        def __init__(self, size) -> None:
            ...

        def display(self) -> None:
            ...
    ```

    La classe Gameboard représente le plateau de jeu.
    Elle possède deux attributs :
    - un entier _size représentant la taille du plateau de jeu
    - une liste d'entier _board représentant les cases du plateau de jeu

    Elle possède deux méthodes :
    - un constructeur
    - une méthode `display()` permettant d'afficher l'état du plateau de jeu dans la console

- ### hound\.py

    Contient la classe Hound.
    <br>

    ```python
    class Hound:
        @property
        def row_pos(self) -> int:
            ...

        @property
        def col_pos(self) -> int:
            ...

        def __init__(self, row_pos, col_pos) -> None:
            ...

        def can_move_to(self, gameboard: Gameboard, new_row: int, new_col: int) -> bool:
            ...

        def move(self, gameboard: Gameboard) -> None:
            ...

        def can_move(self, gameboard: Gameboard) -> bool:
            ...
    ```

    La classe Hound représente les pions Hound.
    Elle possède deux attributs :
    - un entier _row_pos représentant la position en ligne du pion
    - un entier _col_pos représentant la position en colonne du pion

    Elle possède quatre méthodes :
    - un constructeur
    - une méthode `can_move_to()` indiquant si le pion peut se déplacer sur les coordonnées passées en paramètres
    - une méthode `move()` permettant de déplacer le pion sur une nouvelle case
    - une méthode `can_move()` indiquant si il existe un déplacement possible pour le pion

- ### fox\.py

    Contient la classe Fox, héritée de Hound.
    <br>

    ```python
    class Fox(Hound):
        def __init__(self, row_pos, col_pos) -> None:
            ...

        def can_move_to(self, gameboard: Gameboard, new_row: int, new_col: int) -> bool:
            ...

        def can_move(self, gameboard: Gameboard) -> bool:
            ...

        def win(self) -> bool:
            ...
    ```

    La classe Fox représente le pion Fox.
    Elle hérite des deux attributs de Hound.
    Elle possède quatre méthodes :
    - un constructeur
    - une méthode `can_move_to()` héritée de Hound mais surchargée pour la logique propre au pion Fox
    - une méthode `can_move()` héritée de Hound mais surchargée pour la logique propre au pion Fox
    - une méthode `win()` indiquant si le pion est arrivé sur la première ligne du plateau de jeu

    Elle hérite également de la méthode `move()` de Hound.

- ### fox_and_hounds\.py

    Contient la classe FoxAndHounds.
    <br>

    ```python
    class Gameboard:
        @property
        def gameboard(self) -> Gameboard:
            ...

        @property
        def fox(self) -> Fox:
            ...

        @property
        def hounds(self) -> list[Hound]:
            ...

        def __init__(self, size) -> None:
            ...

        def fox_and_hounds(self) -> None:
            ...
    ```

    La classe FoxAndHounds représente une partie de Fox and Hounds.
    Elle possède trois attributs :
    - un Gameboard _gameboard représentant le plateau de jeu
    - un Fox _fox représentant le pion Fox
    - une liste de Hound _hounds représentant les pions Hounds

    Elle possède deux méthodes :
    - un constructeur
    - une méthode `fox_and_hounds()` représentant la boucle de jeu.


---

## Points importants

- ### Logique de jeu

    ```python
    def main() -> None:
        size = int(input("Size of the board (natural number): "))
        game = FoxAndHounds(size)
        game.fox_and_hounds()

    class FoxAndHound:
    def __init__(self, size: int = 8) -> None:
        self.gameboard = Gameboard(size)

    def fox_and_hounds(self) -> None:
        # La boucle de jeu
        ...
    ```

    La boucle principale du jeu est modélisée par la méthode `fox_and_hounds()` de la classe FoxAndHounds.<br>
    Une instance de cette classe est créée dans la fonction `main()`, qui demande à l’utilisateur de saisir la taille du plateau (un nombre naturel, de préférence multiple de 4).
    Cette taille est ensuite transmise au constructeur de la classe, qui initialise le plateau via la classe Gameboard.<br>
    Une fois l’objet instancié, l’appel à `fox_and_hounds()` lance la boucle de jeu.
    Le programme s’exécute jusqu’à la fin de la partie, moment où la méthode se termine, entraînant la fin du programme.<br>
    La méthode `fox_and_hounds()` gère le déroulement complet de la partie :

    - Le programme boucle sur la méthode tant que la partie n'est pas finie.
    - Le joueur fox joue en premier. Si il n'a plus de coup légal ou si il finit son tour sur la première ligne du plateau, le vainqueur est annoncé et la méthode s'arrête.
    - Le joueur hound joue en second. Si il n'a aucun coup légal, le vainqueur est annoncé et la méthode s'arrête. Sinon, il choisit un de ses pions et réalise un déplacement.

    Entre chaque coup, la méthode affiche l'état du plateau de jeu.

- ### Encapsulation

    Les méthodes getter et setter permettent de contrôler l’accès et la modification des attributs dits "privés" d'une classe, tout en respectant le principe d'encapsulation.<br>
    Nous utilisons dans ce projet la manière Pythonique d’appliquer ce principe tout en restant flexible et en allégeant l'écriture du code : les décorateurs `@property`.
    <br>


    ```python
    class Hound:
    @property
    def row_pos(self) -> int:
    """ Le getter de la propriété """
        return self._row_pos

    @row_pos.setter
    def row_pos(self, row_pos: int) -> None:
    """ Le setter de la propriété """
        self._row_pos = row_pos

    def move(self, gameboard: Gameboard) -> None:
        self.row_pos = new_row # Appel implicite du setter
    ```

    Ici, l’accès à l’attribut _row_pos se fait exclusivement via la propriété row_pos. L’affectation dans `move()` déclenche automatiquement le setter, qui modifie la valeur interne de l’attribut.<br>
    Par convention, un attribut précédé d’un underscore (_row_pos) indique qu’il ne doit pas être accédé directement depuis l’extérieur de la classe.
    Le double underscore (__row_pos) active un name mangling, mais n’offre pas une véritable protection ; nous ne jugeons pas son usage nécessaire sur ce projet.

- ### Héritage

    En programmation orientée objet, une classe enfant peut hériter les attributs et les méthodes d'une classe parent. Dans ce projet, c'est le cas de la classe Fox, qui représente une version plus spécialisée d’un objet de classe Hound.<br>
    La classe enfant hérite automatiquement de tous les comportements du parent, mais elle peut les surcharger ou ajouter des méthodes spécifiques à sa spécialisation.
    <br>


    ```python
    from models.hound import Hound

    class Fox(Hound):
        def __init__(self, row_pos: int = 0, col_pos: int = 0) -> None:
            # Le constructeur de l'enfant fait appel à celui du parent
            super().__init__(row_pos, col_pos) 

        # Une méthode héritée de Hound, mais surchargée dans Fox
        def can_move(self, gameboard):
            # Logique spécifique (mouvements diagonaux vers le haut)
            ...

        # Une méthode propre à la classe Fox
        def win(self) -> bool:
            return self.row_pos == 0
    ```
    Et dans la classe parent :
    <br>


    ```python
    class Hound:
        # Une méthode définie dans Hound et héritée par Fox
        def move(self, gameboard: Gameboard) -> None:
            ...
    ```

    - Le constructeur de Fox utilise `super().__init__()` pour appeler celui de Hound.
    Cela permet à Fox d’hériter automatiquement des attributs _row_pos et _col_pos, ainsi que des getters et setters de propriété définis dans Hound.

    - La méthode `can_move()` est héritée de Hound, mais surchargée dans Fox car la logique diffère : un Fox peut se déplacer sur les diagonales vers le haut, contrairement aux Hounds.

    - La méthode `win()` est définie dans la classe Fox. Fox hérite de Hound, mais Hound n'hérite pas de Fox. Cette méthode spécifique n'existe donc que dans la classe Fox.

    - La méthode `move()` définie dans Hound est automatiquement disponible dans Fox.
    Comme sa logique reste valable pour le Fox, il n’est pas nécessaire de la redéfinir.


---

## Scénarios classiques et cas particuliers

- ### Partie complète : victoire des Hounds

    ```console
    > py main.py
    Size of the board (natural number): 4

    . 1 . 2        
    . . . .        
    . . . .        
    . . F .        

    Fox to move :  
    Which row    : 3
    Which column : 2

    . 1 . 2
    . . . .
    . F . .
    . . . .

    Choose a hound : 2
    Hound n°2 to move :
    Which row    : 2   
    Which column : 3

    . 1 . .
    . . 2 .
    . F . .
    . . . .

    Fox to move :
    Which row    : 2
    Which column : 1

    . 1 . .
    F . 2 .
    . . . .
    . . . .

    Choose a hound : 2
    Hound n°2 to move :
    Which row    : 3
    Which column : 2

    . 1 . .
    F . . .
    . 2 . .
    . . . .

    Hounds win
    ```

    Le déroulement classique d'une partie.
    Dans cette partie, le Fox n'a plus de mouvement possible. Le programme reconnaît la victoire des Hounds, et la partie s'arrête.

- ### Victoire du Fox : cas n°1

    ```console
    . . . 2
    . . F .
    . 1 . .
    . . . .

    Fox to move :
    Which row    : 1
    Which column : 2

    . F . 2
    . . . .
    . 1 . .
    . . . .

    Fox wins
    ```

    Dans le cas où le Fox arrive sur la dernière ligne, le programme reconnaît la victoire du fox. La partie s'arrête immédiatemment.

- ### Victoire du Fox : cas n°2

    ```console
    . . . 2
    . . . .
    . F . .
    . . 1 .

    Fox to move :
    Which row    : 2
    Which column : 3

    . . . 2
    . . F .
    . . . .
    . . 1 .

    Fox wins
    ```

    Dans le cas où les Hounds n'ont plus de mouvements possibles, le programme reconnaît la victoire du fox. La partie s'arrête immédiatemment.

- ### Gestion des IndexError

    ```console
    . 1 . 2        
    . . . .        
    . . . .        
    . . F .        

    Fox to move :  
    Which row    : -1   
    Which column : -1
    Which row    : 3
    Which column : 2

    . 1 . 2
    . . . .
    . F . .
    . . . .
    ```

    Dans le cas où la case est en dehors des limites du plateau, le programme ne teste pas la liste et demande immédiatement à l'utilisateur de saisir de nouvelles coordonnées.

- ### Déplacement impossible

    ```console
    . 1 . 2        
    . . . .        
    . . . .        
    . . F .        

    Fox to move :  
    Which row    : 2
    Which column : 1
    Which row    : 3
    Which column : 2

    . 1 . 2
    . . . .
    . F . .
    . . . .
    ```

    Dans le cas où la case existe mais le pion ne peut pas directement s'y déplacer, le programme demande à l'utilisateur de saisir des nouvelles coordonnées.

- ### Case occupée

    ```console
    . 1 . .
    . . 2 .
    . F . .
    . . . .

    Fox to move :
    Which row    : 2
    Which column : 3
    Which row    : 2
    Which column : 1

    . 1 . .
    F . 2 .
    . . . .
    . . . .
    ```

    Dans le cas où la case est déjà occupée, le programme demande à l'utilisateur de saisir des nouvelles coordonnées.

- ### Création du plateau

    ```console
    py main.py
    Size of the board (natural number): 3

    . 1 . 2
    . . . .
    . . . .
    . . F .
    ```

    Le plateau de jeu est initialisé avec une taille égale au premier multiple de 4 supérieur ou égal à l'input de l'utilisateur.

---

## Extensions possibles

- ### Intégration dans une collection

    Ce programme peut être facilement intégré dans une collection de jeux jouables en CLI, en l'important comme module Python.
    <br>


    ```python
    def main() -> None:
        # Définition de main
        ...

    if __name__=="__main__":
        main() # Appel de la fonction main
    ```

    La définition d’une fonction `main()` dans le fichier main\.py, suivie de son appel sous condition, présente deux avantages majeurs : 
    1. Cette structure assure que tout le code est lu et interprété avant que la fonction `main()` ne soit appelée, évitant ainsi toute erreur d’appel à une fonction non encore déclarée. 
    2. Lorsqu’un fichier Python est importé comme module dans un autre programme, le code placé dans le bloc `if __name__=="__main__":` n’est pas exécuté. Cela nous permet d'importer le module sans lancer automatiquement le jeu.<br>

    Chaque module de la collection peut ainsi contenir sa propre fonction `main()` et être exécuté de manière indépendante.

- ### Graphical User Interface

    Cette version du jeu repose sur des entrées textuelles et un affichage ASCII de l'état du plateau de jeu.
    Nous pourrions utiliser une bibliothèque telle que Tkinter pour ajouter un affichage graphique à notre jeu, tout en conservant la logique de jeu déjà implémentée.
    <br>


    ```python
    import tkinter

    class GUI:
        def __init__(self, game: FoxAndHounds) -> None:
            self.game = game
            self.root = tkinter.Tk()
            self.root.title("Fox and Hounds")
            self.draw_board()
            ...

        def draw_board(self) -> None:
            # Logique d'affichage
            ...
    ```

    Grâce à la programmation orientée objet et la séparation claire des responsabilités, nous pouvons simplement supprimer la méthode `display()` de la classe Gameboard et transférer la responsabilité de l'affichage à une nouvelle classe GraphicalUserInterface. Le reste du code est inchangé car la logique de jeu et l'affichage sont indépendants l'un de l'autre.

