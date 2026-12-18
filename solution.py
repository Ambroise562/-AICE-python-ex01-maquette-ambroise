def solution(board) :
    total = 0
    n , c = len (board) , len(board[0])


    #Compter le dessus et le dessous
    for i in range(n):
        for j in range(c) :
            if board != 0 : total += 2 

    #Faces latérales
    for i in range (c) : total += board[0][i] + board[-1][i]
    for i in range (n) : total += board[i][0] + board[i][0]


    #Faces visibles des grands batiments
    for i in range(n):
        for j in range(c-1) : total += abs(board[i][j] - board[i][j+1])

    for i in range(n-1):
        for j in range(c) : total += abs(board[i][j] - board[i+1][j])

    return total

print(solution([[1,2],[0,1]]))

