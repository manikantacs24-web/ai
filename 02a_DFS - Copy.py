def display(state):
    for i in range(0,9,3): print(state[i:i+3])
    print()
def get_neighbors(state):
    neighbors=[]
    blank=state.index(0)
    row,col=divmod(blank,3)
    for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        r,c=row+dr,col+dc
        if 0<=r<3 and 0<=c<3:
            j=r*3+c
            new=list(state)
            new[blank],new[j]=new[j],new[blank]
            neighbors.append(tuple(new))
    return neighbors
start=(1,2,3,4,0,6,7,5,8)
goal=(1,2,3,4,5,6,7,8,0)
def dfs(initial,goal):
    stack=[initial]
    parent={initial:None}
    while stack:
        current=stack.pop()
        if current==goal:
            path=[]
            while current is not None:
                path.append(current); current=parent[current]
            return path[::-1]
        for neighbor in reversed(get_neighbors(current)):
            if neighbor not in parent:
                parent[neighbor]=current
                stack.append(neighbor)
    return None
solution=dfs(start,goal)
print('Initial State:'); display(start)
print('Goal State:'); display(goal)
if solution:
    print('Solution Found! Number of moves:',len(solution)-1)
    for i,state in enumerate(solution):
        print('Step',i); display(state)
else: print('No solution found.')
