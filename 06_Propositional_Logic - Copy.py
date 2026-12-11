from itertools import product
def KB(P,Q,R):
    return ((not Q) or P) and ((not P) or (not Q)) and (Q or R)
def entails(query):
    for P,Q,R in product([True,False],repeat=3):
        if KB(P,Q,R) and not query(P,Q,R): return False
    return True
print('P Q R | KB')
for P,Q,R in product([True,False],repeat=3): print(P,Q,R,'|',KB(P,Q,R))
queries={'R':lambda P,Q,R:R,'R -> P':lambda P,Q,R:not R or P,'Q -> R':lambda P,Q,R:not Q or R}
for name,query in queries.items(): print('KB entails',name,':',entails(query))
