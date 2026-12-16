"""Print the LaTeX appendix of paper-k4: the source triangulations H and, per family, C, H minus D and phi."""
import json, re
DATA = 'data/'
fam = {}
for r in (3, 4, 5, 6, 7, 8, 9, 0, 1):
    J = json.load(open(DATA + 'family4_mod%d.json' % r)); R = J['recipe']
    src = re.search(r'witness4_n(\d+)\.json', J['found_by']).group(1)
    fam[r] = (src, R)
srcs = sorted({v[0] for v in fam.values()}, key=int)
out = []
out.append(r'\section*{Appendix: the discs of Table~\ref{tab:families}}')
out.append(r'''The source triangulations $H_{14}$, $H_{23}$, $H_{24}$ (files \texttt{data/witness4\_n14.json},
\texttt{n23}, \texttt{n24}) are given by their faces; a face $abc$ means $\{a,b,c\}$.''')
for n in srcs:
    F = json.load(open(DATA + 'witness4_n%s.json' % n))['faces']
    seq = json.load(open(DATA + 'witness4_n%s.json' % n))['seq']
    out.append(r'\par\medskip\noindent $H_{%s}$ (degrees $%s$):' % (n, ' '.join(re.sub(r'\^1$', '', t).replace('^', '^{') + ('}' if '^' in re.sub(r'\^1$', '', t) else '') for t in seq.split()).replace(' ', r'\,')))
    out.append(r'{\small ' + ', '.join('%d\\,%d\\,%d' % tuple(f) for f in F) + '.}')
out.append(r'''\par\medskip\noindent For each residue $r$ the table gives the cycle $C$ of $H$, the faces of the complementary disc
$H\setminus D$ (so $D$ consists of all other faces of $H$), and $\varphi$ as the list of images of the vertices of $C$
in $\partial S$.''')
out.append(r'\begin{center}\small\begin{tabular}{clll}\toprule')
out.append(r'$r$ & $H$, $C$ & faces of $H\setminus D$ & $\varphi(C)$\\\midrule')
for r in (3, 4, 5, 6, 7, 8, 9, 0, 1):
    src, R = fam[r]
    H = [tuple(x) for x in json.load(open(DATA + 'witness4_n%s.json' % src))['faces']]
    Bs = {frozenset(f) for f in R['B']}
    comp = [f for f in H if frozenset(f) not in Bs]
    assert len(comp) + len(R['B']) == len(H)
    img = [R['cyc'][R['map'][j]] for j in range(len(R['Bcyc']))]
    cf = ', '.join('%d\\,%d\\,%d' % f for f in comp)
    # wrap long face lists
    parts = cf.split(', '); lines = []; cur = []
    for p in parts:
        cur.append(p)
        if len(cur) == 6: lines.append(', '.join(cur)); cur = []
    if cur: lines.append(', '.join(cur))
    cell = r'\begin{tabular}[t]{@{}l@{}}' + r'\\'.join(lines) + r'\end{tabular}'
    out.append(r'%d & $H_{%s}$, $(%s)$ & %s & $(%s)$\\' % (r, src, ','.join(map(str, R['Bcyc'])), cell, ','.join(map(str, img))))
out.append(r'\bottomrule\end{tabular}\end{center}')
print('\n'.join(out))
