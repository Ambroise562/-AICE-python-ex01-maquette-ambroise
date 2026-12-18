def solution(board):
    n = len(board) 
    n_ac = 0 
    n_exist = sum([sum(i) for i in board])*6

    #lignes
    for i in range(n):
        for j in range (len(board[i])-1) :
            n_ac += min (board [i][j] , board [i][j+1])

    #colonnes
    for   i in range (n-1):
        for j in range (len(board[i])) :
            n_ac += min (board [i][j] , board [i+1][j])

    #hauteurs 
    for i in range (n):
        for j in range (len(board[i])) :
            if board [i][j] > 0 : n_ac += board [i][j]-1

    total = n_exist - n_ac*2

    return total





