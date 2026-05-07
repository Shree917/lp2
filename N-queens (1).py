N = 4

def print_board(board):
    for row in board:
        print(" ".join(str(x) for x in row))
    print()


def is_safe(board,row,col):

    for i in range(col):
        if board[row][i] == 1:
            return False
    
    i = row
    j = col 

    while i>=0 and j>=0:
        if board[i][j] == 1:
            return False

        i -= 1
        j -= 1

    i = row 
    j = col 

    while i < N and j >= 0:
        if board[i][j] == 1:
            return False
        
        i += 1
        j -= 1
    
    return True

def solve_nq(board,col):

    if col >= N:
        return True

    for i in range(N):

        if is_safe(board,i,col):

            board[i][col] = 1

            if solve_nq(board,col+1):
                return True 

            board[i][col] = 0


    return False


def solve():

    board=[[0 for _ in range(N)] for _ in range(N)]

    if not solve_nq(board,0):
        print("No solution\n")
        return
    
    print_board(board)

solve()