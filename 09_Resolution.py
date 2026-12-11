clauses=[{'~food(Peanuts)','likes(John,Peanuts)'},{'~eats(Anil,Peanuts)','killed(Anil)','food(Peanuts)'},{'eats(Anil,Peanuts)'},{'alive(Anil)'},{'~alive(Anil)','~killed(Anil)'},{'~likes(John,Peanuts)'}]
def complement(literal):
    return literal[1:] if literal.startswith('~') else '~'+literal
def resolution(clauses):
    while True:
        new=[]
        for i in range(len(clauses)):
            for j in range(i+1,len(clauses)):
                for literal in sorted(clauses[i]):
                    opposite=complement(literal)
                    if opposite in clauses[j]:
                        resolvent=(clauses[i]-{literal}) | (clauses[j]-{opposite})
                        if any(complement(x) in resolvent for x in resolvent): continue
                        if resolvent not in clauses and resolvent not in new:
                            print(clauses[i],'+',clauses[j]); print('Resolvent:',resolvent)
                            if not resolvent: return True
                            new.append(resolvent)
        if not new: return False
        clauses.extend(new)
print('John likes Peanuts is PROVED.' if resolution(clauses) else 'Query could not be proved.')
