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
def heuristic(state,goal):
    return sum(abs(i//3-goal.index(t)//3)+abs(i%3-goal.index(t)%3) for i,t in enumerate(state) if t)
def astar(start,goal):
    open_list=[(heuristic(start,goal),0,start,[start])]
    best_g={start:0}
    while open_list:
        open_list.sort(key=lambda x:x[0])
        f,g,current,path=open_list.pop(0)
        if g!=best_g.get(current): continue
        if current==goal: return path
        for neighbor in get_neighbors(current):
            new_g=g+1
            if new_g<best_g.get(neighbor,float('inf')):
                best_g[neighbor]=new_g
                open_list.append((new_g+heuristic(neighbor,goal),new_g,neighbor,path+[neighbor]))
    return None
solution=astar(start,goal)
print('Initial State:'); display(start)
print('Goal State:'); display(goal)
if solution:
    print('Solution Found! Number of moves:',len(solution)-1)
    for i,state in enumerate(solution):
        print('Step',i); display(state)
else: print('No solution found.')
