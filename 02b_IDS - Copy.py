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
def dls(state,goal,limit,path,visited,levels):
    levels.setdefault(len(path)-1,[]).append(state)
    if state==goal: return path
    if limit==0: return None
    visited.add(state)
    for new in get_neighbors(state):
        if new not in visited:
            result=dls(new,goal,limit-1,path+[new],visited,levels)
            if result is not None: return result
    visited.remove(state)
    return None
def ids(start,goal):
    for depth in range(32):
        print('DEPTH LIMIT:',depth)
        levels={}
        result=dls(start,goal,depth,[start],set(),levels)
        for level in sorted(levels):
            print('Depth',level)
            for state in levels[level]: display(state)
        if result is not None: return result
    return None
solution=ids(start,goal)
print('Initial State:'); display(start)
print('Goal State:'); display(goal)
if solution:
    print('Solution Found! Number of moves:',len(solution)-1)
    for i,state in enumerate(solution):
        print('Step',i); display(state)
else: print('No solution found.')
