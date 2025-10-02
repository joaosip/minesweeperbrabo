import random

print("Welcome to a text-based minesweeper game!")
pname = input("What is your name, player? ")
print(f"Very well, {pname.split()[0]}.")

playagain = True
while playagain:
    hsize = input("Let's set up your game. How many rows do you want? ")
    while not str(hsize).isdigit() or int(hsize) < 2:
        if not hsize.isdigit() or int(hsize) < 1:
            print("That's not a valid number of rows, try again.")
        elif int(hsize) < 2:
            print("You need at least 2 rows to play for a challenge, try again.")
        hsize = input("How many rows? ")
    hsize = int(hsize)

    wsize = input("And how many columns? ")
    while not str(wsize).isdigit() or int(wsize) < 2:
        if not wsize.isdigit() or int(wsize) < 1:
            print("That's not a valid number of columns, try again.")
        elif int(wsize) < 2:
            print("You need at least 2 columns to play for a challenge, try again.")
        wsize = input("How many columns? ")
    wsize = int(wsize)

    nmines = input("How many mines? If you wish, leave blank for default difficulty. ")
    while nmines != "" and (
        not str(nmines).isdigit()
        or int(nmines) < 1
        or int(nmines) >= int(hsize) * int(wsize)
    ):
        if not nmines.isdigit() or int(nmines) < 1:
            print("That's not a valid number of mines, try again.")
        elif int(nmines) >= int(hsize) * int(wsize):
            print("You can't have that many mines, are you crazy? Try again.")
        nmines = input("How many mines? ")
    if nmines != "" and int(nmines) <= (hsize * wsize) // 10:
        print("So few? Pussy.")
    nmines = int(nmines) if nmines != "" else (hsize * wsize) // 6

    board = []
    for rows in range(hsize):
        board.append(["▢"] * wsize)

    indices = [(i, j) for i, sub in enumerate(board) for j in range(len(sub))]
    mines = random.sample(indices, nmines)

    game_over = False
    while not game_over:
        if not any("▢" in row for row in board):
            print("Congratulations! You've cleared the board!")
            game_over = True
            playagain = input("Do you want to play again? (y/n) ").lower() == "y"
            if playagain:
                break
        print("\nCurrent board:\n")
        line = " ‎ ‎ ‎ "
        for item in range(len(board[0])):
            if item + 1 < 10:
                line += str(1 + item) + " ‎ "
            else:
                line += str(1 + item) + " "
        print(line)
        print()
        line = ""

        for row in range(len(board)):
            if row + 1 < 10:
                line += str(1 + row) + " ‎ ‎ "
            else:
                line += str(1 + row) + " ‎ "
            for item in board[row]:
                line += item + " ‎ "
            print(line)
            line = ""
        print()

        play = input("Select an option:\n1. Reveal a square\n2. Place/remove a flag\n")
        if play == "1":
            revealrow = int(input("Enter the row of the square: "))
            revealcol = int(input("Enter the column of the square: "))
            if revealrow > hsize or revealrow < 1 or revealcol > wsize or revealcol < 1:
                print()
                print("That's out of bounds, try another.")
                continue
            elif (
                board[revealrow - 1][revealcol - 1] != " "
                or not board[revealrow - 1][revealcol - 1].isdigit()
            ) and not (revealrow - 1, revealcol - 1) in mines:
                board[revealrow - 1][revealcol - 1] = " "

                for checkrow in range(revealrow - 2, revealrow + 1):
                    for checkitem in range(revealcol - 2, revealcol + 1):
                        if (
                            checkrow < 0
                            or checkitem < 0
                            or checkrow >= len(board)
                            or checkitem >= len(board[0])
                        ):
                            continue
                        elif (
                            board[checkrow][checkitem] != " "
                            and (checkrow, checkitem) not in mines
                        ):
                            numbormines = 0
                            for checkrowbor in range(checkrow - 1, checkrow + 2):
                                for checkitembor in range(checkitem - 1, checkitem + 2):
                                    if (
                                        checkrowbor < 0
                                        or checkitembor < 0
                                        or checkrowbor >= len(board)
                                        or checkitembor >= len(board[0])
                                    ):
                                        continue
                                    elif (checkrowbor, checkitembor) in mines:
                                        numbormines += 1
                            if numbormines > 0:
                                board[checkrow][checkitem] = str(numbormines)
                            else:
                                board[checkrow][checkitem] = " "
            elif (revealrow - 1, revealcol - 1) in mines:
                game_over = True
                print("BOOM! You hit a mine! Game over.")
                for mine in mines:
                    board[mine[0]][mine[1]] = "✲"
                print("\nFinal board:\n")
                line = " ‎ ‎ ‎ "
                for item in range(len(board[0])):
                    if item + 1 < 10:
                        line += str(1 + item) + " ‎ "
                    else:
                        line += str(1 + item) + " "
                print(line)
                print()
                line = ""

                for row in range(len(board)):
                    if row + 1 < 10:
                        line += str(1 + row) + " ‎ ‎ "
                    else:
                        line += str(1 + row) + " ‎ "
                    for item in board[row]:
                        line += item + " ‎ "
                    print(line)
                    line = ""
                print()
                playagain = input("Do you want to play again? (y/n) ").lower() == "y"
                if playagain:
                    break
                else:
                    print("Thanks for playing! Goodbye.")
                    exit()
            else:
                print("That square has already been revealed, try another.")
                continue
        elif play == "2":
            flagrow = int(input("Enter the row of the square: "))
            flagcol = int(input("Enter the column of the square: "))
            if flagrow > hsize or flagrow < 1 or flagcol > wsize or flagcol < 1:
                print()
                print("That's out of bounds, try another.")
                continue
            elif board[flagrow - 1][flagcol - 1] == "▢":
                board[flagrow - 1][flagcol - 1] = "⚑"
            elif board[flagrow - 1][flagcol - 1] == "⚑":
                board[flagrow - 1][flagcol - 1] = "▢"
            else:
                print("You can't place a flag on a revealed square, try another.")
                continue
