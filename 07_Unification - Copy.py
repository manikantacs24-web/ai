def unify(x,y,substitution=None):
    if substitution is None: substitution={}
    if x==y: return substitution
    if isinstance(x,str) and x.islower():
        substitution[x]=y; return substitution
    if isinstance(y,str) and y.islower():
        substitution[y]=x; return substitution
    if isinstance(x,tuple) and isinstance(y,tuple):
        if x[0]!=y[0] or len(x)!=len(y): return None
        for a,b in zip(x[1:],y[1:]):
            substitution=unify(a,b,substitution)
            if substitution is None: return None
        return substitution
    return None
E1=('Eats','x','Apple')
E2=('Eats','Riya','y')
result=unify(E1,E2)
print('Unification Successful' if result is not None else 'Unification Failed')
print('Substitution:',result)
