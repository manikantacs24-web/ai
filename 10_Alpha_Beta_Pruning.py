tree=[[[10,9],[14,18]],[[5,4],[50,3]]]
pruned=[]
def get_leaves(node):
    if isinstance(node,int): return [node]
    return [leaf for child in node for leaf in get_leaves(child)]
def alpha_beta(node,alpha,beta,maximizing=True):
    if isinstance(node,int): return node
    value=float('-inf') if maximizing else float('inf')
    for i,child in enumerate(node):
        score=alpha_beta(child,alpha,beta,not maximizing)
        if maximizing:
            value=max(value,score); alpha=max(alpha,value)
        else:
            value=min(value,score); beta=min(beta,value)
        if alpha>=beta:
            for remaining in node[i+1:]: pruned.extend(get_leaves(remaining))
            break
    return value
result=alpha_beta(tree,float('-inf'),float('inf'))
print('Optimal Root Value:',result)
print('Pruned Nodes:',pruned)
print('Best Path:',result)
