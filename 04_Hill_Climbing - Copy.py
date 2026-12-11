def calculate_cost(board):
    return sum(board[i]==board[j] or abs(board[i]-board[j])==j-i for i in range(len(board)) for j in range(i+1,len(board)))
def hill_climbing(board):
    n=len(board)
    while True:
        cost=calculate_cost(board)
        print('State:',board,'Cost:',cost)
        if cost==0: return board
        best_board,best_cost=board[:],cost
        for col in range(n):
            for row in range(n):
                neighbor=board[:]; neighbor[col]=row
                new_cost=calculate_cost(neighbor)
                if new_cost<best_cost: best_board,best_cost=neighbor,new_cost
        if best_cost>=cost:
            print('Local Minimum!'); return None
        board=best_board
print('Final Solution:',hill_climbing([0,0,0,0]))
