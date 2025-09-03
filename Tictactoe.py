from random import randrange
running = True
board = [[str("blank") for i in range(3)] for j in range(3)]
board[1][1] = "X"
a = 0
for i in range(3):
    for j in range(3):
        a = a + 1
        if board[i][j] == "blank":
            board[i][j] = str(a)

def render():
    print("+-------+-------+-------+")
    print("|       |       |       |")
    print("|   " + board[0][0] + "   |   " + board[0][1] + "   |   " + board[0][2] + "   |")
    print("|       |       |       |")
    print("+-------+-------+-------+")
    print("|       |       |       |")
    print("|   " + board[1][0] + "   |   " + board[1][1] + "   |   " + board[1][2] + "   |")
    print("|       |       |       |")
    print("+-------+-------+-------+")
    print("|       |       |       |")
    print("|   " + board[2][0] + "   |   " + board[2][1] + "   |   " + board[2][2] + "   |")
    print("|       |       |       |")
    print("+-------+-------+-------+")


def make_list_of_free_fields(free_field):
    b = 0
    for i in range(3):
        for j in range(3):
            b = b + 1
            if board[i][j] != "X" and board[i][j] != "O":
                free_field.append(b)


def draw_move():
    free_field = []
    make_list_of_free_fields(free_field)
    draw = randrange(len(free_field))
    for i in range(3):
        for j in range(3):
            if board[i][j] == str(free_field[int(draw)]):
                board[i][j] = "X"


def enter_move():
    free_field = []
    make_list_of_free_fields(free_field)
    if free_field:
        move = input("Enter your move:")
        if int(move) in free_field:
            for i in range(3):
                for j in range(3):
                    if board[i][j] == move:
                        board[i][j] = "O"
                        render()
                        if victory_for("O"):
                            draw_move()
                            render()
                            if victory_for("X"):
                                return True
                            else:
                                print("You Lose")
                                return False
                        else:
                            print("You Win")
                            return False
        else:
            print("Type one of the numbers shown on the Tic-Tac-Toe board")
            return True
    else:
        print("Its a Tie")
        return False


def victory_for(sign):
    for i in range(3):
        if board[i][0] == sign and board[i][1] == sign and board[i][2] == sign:
            return False
        if board[0][i] == sign and board[1][i] == sign and board[2][i] == sign:
            return False
    if board[0][0] == sign and board[1][1] == sign and board[2][2] == sign:
        return False
    if board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:
        return False
    else:
        return True


render()
while running:
    running = enter_move()
