facts=[('American','Robert'),('Enemy','CountryA','America'),('Missile','M1'),('Owns','CountryA','M1')]
def forward_chaining(facts):
    while True:
        new=set()
        for f in facts:
            if f[0]=='Enemy': new.add(('Hostile',f[1]))
            if f[0]=='Missile': new.add(('Weapon',f[1]))
        for m in facts:
            for o in facts:
                if m[0]=='Missile' and o[0]=='Owns' and m[1]==o[2]: new.add(('Sells','Robert',m[1],o[1]))
        for s in facts:
            if s[0]=='Sells' and ('American',s[1]) in facts and ('Weapon',s[2]) in facts and ('Hostile',s[3]) in facts:
                new.add(('Criminal',s[1]))
        new-=set(facts)
        if not new: return facts
        for f in sorted(new): print('Derived:',f); facts.append(f)
knowledge_base=forward_chaining(facts)
print('Query Proved: Robert is a Criminal' if ('Criminal','Robert') in knowledge_base else 'Query Not Proved')
