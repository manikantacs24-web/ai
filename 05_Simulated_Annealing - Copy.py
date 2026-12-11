import random, math
N=8
def calculate_cost(board):
    return sum(board[i]==board[j] or abs(board[i]-board[j])==j-i for i in range(len(board)) for j in range(i+1,len(board)))
def simulated_annealing():
    board=[random.randrange(N) for _ in range(N)]
    temperature=100.0
    current_cost=calculate_cost(board)
    for iteration in range(100000):
        if current_cost==0 or temperature<0.001: break
        col=random.randrange(N)
        old=board[col]
        board[col]=random.choice([r for r in range(N) if r!=old])
        new_cost=calculate_cost(board)
        delta=new_cost-current_cost
        if delta<0 or random.random()<math.exp(-delta/temperature): current_cost=new_cost
        else: board[col]=old
        temperature*=0.99
    return board,current_cost
solution,cost=simulated_annealing()
print('Solution found!' if cost==0 else 'No solution found within the iteration limit.')
print('Queen positions:',solution)
print('Number of attacking pairs:',cost)
for row in range(N):
    print(' '.join('Q' if solution[col]==row else '.' for col in range(N)))
