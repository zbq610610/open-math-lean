"""If band patterns are defined literally as in main.tex l.233-237 (only 'twelve triangles distinct'),
does the pattern graph change on its cycles?"""
import sys; sys.path.insert(0, '.')
import r1lib as L
loose = L.all_patterns(check_annulus=False)
keys, U, arcs = L.pattern_graph(loose)
def reach(s):
    seen=set(); st=[s]
    while st:
        x=st.pop()
        for y in arcs.get(x,()):
            if y not in seen: seen.add(y); st.append(y)
    return seen
oncyc=[v for v in range(len(keys)) if v in reach(v)]
nonann=[v for v in oncyc if not L.is_annulus(list(keys[v]))]
print('loose patterns', len(keys), 'on cycles', len(oncyc), 'non-annulus patterns on cycles', len(nonann))
