/*
 * vgen.c -- referee1's independent exhaustive generator of sphere triangulations
 * with a prescribed degree multiset (all degrees >= 3 allowed, used here with >= 5).
 *
 * Method: VERTEX COMPLETION.  The state is a set of oriented triangles.  At every
 * step we choose an incomplete vertex v (one whose link is not yet a closed cycle)
 * by a fixed rule (fewest missing neighbours, then smallest label) and close its
 * whole rotation in one go: the link of v is a disjoint union of directed paths;
 * we choose a cyclic order of these paths and the sequence of neighbours that fill
 * each gap between consecutive paths.  Each filling neighbour is either a NEW vertex
 * (whose degree is chosen from the remaining multiset) or an EXISTING incomplete
 * vertex not yet adjacent to v.  Faces are oriented: each directed edge is used by
 * at most one face (orientability), and a vertex is complete exactly when its link
 * is one cycle of length deg(v).  Vertex 0 is a vertex of a chosen degree d0 (any
 * degree that occurs, by default the largest).
 *
 * Completeness: given any oriented sphere triangulation G with this degree
 * multiset, start at a vertex of degree d0 and any neighbour; at each step the
 * chosen vertex v's true rotation in G is one of the cyclic orders / gap fillings
 * enumerated (vertices of G not yet placed are new vertices labelled in order of
 * appearance; placed ones must be incomplete since a complete vertex has all its
 * faces).  Hence every G (in one orientation) is reached.
 * Soundness: at the end every vertex link is a single cycle, faces are coherently
 * oriented, the complex is connected, V=n, and sum deg = 6n-12 gives E=3n-6,
 * F=2n-4, so chi=2: a sphere.  (Solutions are also re-checked in Python.)
 *
 * Pruning: degree caps, premature link cycles, and a genus test: after "unpinching"
 * the partial complex at vertices with several link components we get an orientable
 * surface S' each of whose components must be planar (it embeds in the final
 * sphere), i.e. V'-E+F = 2c'-b (c' components, b boundary cycles).
 *
 * Usage: vgen n d:count ... [-a] [-1] [-c] [-f] [-s d0]
 *   -1 stop at first solution, -c print canonical code of each solution,
 *   -f print faces of first solution, default: count labelled solutions.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 64
#define MAXD 40

static int N;
static int rem[MAXD + 1];
static int D[MAXN];
static int created;
static signed char used[MAXN][MAXN]; /* used[a][b]=c iff oriented face (a,b,c) */
static short fid[MAXN][MAXN];
static unsigned char adjc[MAXN][MAXN];
static int nbr[MAXN];
static int compl_[MAXN];
static int nfaces;
static long long nsol, nodes;
static int opt_first, opt_code, opt_faces, stopflag;
static int fa[4 * MAXN], fb[4 * MAXN], fc[4 * MAXN], fsave[4 * MAXN];

static void link_cycle_check(int x, int b, int c, int *ok) {
    /* link of x gained edge b->c; walk forward from c */
    int cur = c, len = 1;
    while (cur != b) {
        int nx = used[x][cur];
        if (nx < 0) return; /* still a path */
        cur = nx;
        len++;
        if (len > MAXN) { *ok = 0; return; }
    }
    if (len == D[x] && nbr[x] == len) compl_[x] = 1;
    else *ok = 0;
}

/* returns -1 if not placeable (nothing changed), 0 placed but bad, 1 placed ok */
static int place(int a, int b, int c) {
    if (a == b || b == c || a == c) return -1;
    if (used[a][b] >= 0 || used[b][c] >= 0 || used[c][a] >= 0) return -1;
    int f = nfaces;
    fa[f] = a; fb[f] = b; fc[f] = c;
    fsave[f] = compl_[a] | (compl_[b] << 1) | (compl_[c] << 2);
    nfaces++;
    used[a][b] = c; used[b][c] = a; used[c][a] = b;
    fid[a][b] = fid[b][c] = fid[c][a] = f;
    int ok = 1;
    int p[3][2] = {{a, b}, {b, c}, {c, a}};
    for (int i = 0; i < 3; i++) {
        int x = p[i][0], y = p[i][1];
        if (adjc[x][y]++ == 0) { adjc[y][x]++; nbr[x]++; nbr[y]++; }
        else adjc[y][x]++;
    }
    if (nbr[a] > D[a] || nbr[b] > D[b] || nbr[c] > D[c]) ok = 0;
    if (ok) link_cycle_check(a, b, c, &ok);
    if (ok) link_cycle_check(b, c, a, &ok);
    if (ok) link_cycle_check(c, a, b, &ok);
    return ok;
}

static void unplace(void) {
    int f = --nfaces;
    int a = fa[f], b = fb[f], c = fc[f];
    used[a][b] = used[b][c] = used[c][a] = -1;
    int p[3][2] = {{a, b}, {b, c}, {c, a}};
    for (int i = 0; i < 3; i++) {
        int x = p[i][0], y = p[i][1];
        adjc[x][y]--; adjc[y][x]--;
        if (adjc[x][y] == 0) { nbr[x]--; nbr[y]--; }
    }
    compl_[a] = fsave[f] & 1; compl_[b] = (fsave[f] >> 1) & 1; compl_[c] = (fsave[f] >> 2) & 1;
}

/* ---- genus test ---- */
static int uf[4 * MAXN];
static int ufind(int x) { while (uf[x] != x) x = uf[x] = uf[uf[x]]; return x; }

static int planar_ok(void) {
    int Vp = 0, E = 0, F = nfaces, cc, b = 0;
    for (int x = 0; x < created; x++) {
        if (compl_[x]) { Vp++; continue; }
        for (int y = 0; y < created; y++)
            if (used[x][y] >= 0 && used[y][x] < 0) Vp++; /* path starts in link(x) */
    }
    for (int x = 0; x < created; x++)
        for (int y = x + 1; y < created; y++) if (adjc[x][y]) E++;
    for (int i = 0; i < F; i++) uf[i] = i;
    for (int x = 0; x < created; x++)
        for (int y = 0; y < created; y++)
            if (used[x][y] >= 0 && used[y][x] >= 0) {
                int r1 = ufind(fid[x][y]), r2 = ufind(fid[y][x]);
                if (r1 != r2) uf[r1] = r2;
            }
    cc = 0;
    for (int i = 0; i < F; i++) if (ufind(i) == i) cc++;
    static unsigned char vis[MAXN][MAXN];
    memset(vis, 0, sizeof vis);
    for (int x = 0; x < created; x++)
        for (int y = 0; y < created; y++)
            if (used[x][y] >= 0 && used[y][x] < 0 && !vis[x][y]) {
                b++;
                int u = x, w = y;
                while (!vis[u][w]) {
                    vis[u][w] = 1;
                    /* successor: w -> start of path in link(w) containing u */
                    int cur = u, steps = 0;
                    while (used[cur][w] >= 0) { cur = used[cur][w]; if (++steps > MAXN) return 0; }
                    u = w; w = cur;
                }
            }
    return Vp - E + F == 2 * cc - b;
}

/* ---- canonical code (isomorphism incl. reflection) ---- */
static int bestcode[8 * MAXN * MAXN], curcode[8 * MAXN * MAXN], bestlen;
static int canon(void) {
    int lab[MAXN], first[MAXN], q[MAXN];
    bestlen = -1;
    for (int r = 0; r < N; r++)
        for (int f = 0; f < N; f++) {
            if (!adjc[r][f]) continue;
            for (int dir = 0; dir < 2; dir++) {
                for (int i = 0; i < N; i++) lab[i] = -1;
                int qh = 0, qt = 0, cnt = 1, len = 0, better = (bestlen < 0), worse = 0;
                lab[r] = 0; first[r] = f; q[qt++] = r;
                while (qh < qt && !worse) {
                    int u = q[qh++], st = first[u], x = st;
                    do {
                        if (lab[x] < 0) { lab[x] = cnt++; first[x] = u; q[qt++] = x; }
                        int val = lab[x];
                        if (!better) {
                            if (val < bestcode[len]) better = 1;
                            else if (val > bestcode[len]) { worse = 1; break; }
                        }
                        curcode[len++] = val;
                        x = dir ? used[u][x] : used[x][u];
                    } while (x != st);
                    if (worse) break;
                    int val = 99;
                    if (!better) {
                        if (val < bestcode[len]) better = 1;
                        else if (val > bestcode[len]) { worse = 1; break; }
                    }
                    curcode[len++] = val;
                }
                if (!worse && better) { memcpy(bestcode, curcode, len * sizeof(int)); bestlen = len; }
            }
        }
    return bestlen;
}

static void solution(void) {
    nsol++;
    if (opt_code) {
        int L = canon();
        for (int i = 0; i < L; i++) printf("%c", bestcode[i] == 99 ? '.' : 'A' + bestcode[i]);
        printf("\n");
    }
    if (opt_faces && nsol == 1) {
        printf("FACES");
        for (int i = 0; i < nfaces; i++) printf(" %d,%d,%d", fa[i], fb[i], fc[i]);
        printf("\n");
    }
    if (opt_first) stopflag = 1;
}

static void search(void);

static void fill(int v, int np, const int *ps, const int *pe, int mask, int prev) {
    if (stopflag) return;
    int full = (1 << np) - 1;
    /* option A: close the current gap to the start of an unplaced path */
    if (mask == full) {
        int r = place(v, prev, ps[0]);
        if (r >= 0) { if (r == 1 && compl_[v]) search(); unplace(); }
    } else {
        for (int j = 1; j < np; j++) {
            if (mask >> j & 1) continue;
            int r = place(v, prev, ps[j]);
            if (r >= 0) { if (r == 1) fill(v, np, ps, pe, mask | (1 << j), pe[j]); unplace(); }
        }
    }
    if (stopflag) return;
    /* option B: insert one more neighbour after prev */
    if (nbr[v] >= D[v]) return;
    int old = created;
    if (created < N) {
        for (int d = 3; d <= MAXD; d++) {
            if (!rem[d]) continue;
            int w = created++;
            D[w] = d; rem[d]--; compl_[w] = 0; nbr[w] = 0;
            int r = place(v, prev, w);
            if (r >= 0) { if (r == 1) fill(v, np, ps, pe, mask, w); unplace(); }
            created--; rem[d]++;
            if (stopflag) return;
        }
    }
    for (int u = 0; u < old; u++) {
        if (compl_[u] || u == v || adjc[v][u]) continue;
        int r = place(v, prev, u);
        if (r >= 0) { if (r == 1) fill(v, np, ps, pe, mask, u); unplace(); }
        if (stopflag) return;
    }
}

static int sp_depth=0, sp_D=-1, sp_res=0, sp_mod=1; static long long sp_cnt=0, sp_hits[64];
static void search_(void);
static void search(void) {
    if (stopflag) return;
    if (sp_depth<64) sp_hits[sp_depth]++;
    if (sp_depth==sp_D) { long long k=sp_cnt++; if (k%sp_mod!=sp_res) return; }
    sp_depth++; search_(); sp_depth--;
}
static void search_(void) {
    nodes++;
#ifndef NOGENUS
    if (!planar_ok()) return;
#endif
    int v = -1, best = 1 << 30;
    for (int x = 0; x < created; x++)
        if (!compl_[x] && D[x] - nbr[x] < best) { best = D[x] - nbr[x]; v = x; }
    if (v < 0) {
        if (created == N) solution();
        return;
    }
    int ps[MAXN], pe[MAXN], np = 0;
    for (int y = 0; y < created; y++)
        if (used[v][y] >= 0 && used[y][v] < 0) {
            int cur = y;
            while (used[v][cur] >= 0) cur = used[v][cur];
            ps[np] = y; pe[np] = cur; np++;
        }
    if (np == 0 || np > 20) { fprintf(stderr, "internal error np=%d\n", np); exit(2); }
    fill(v, np, ps, pe, 1, pe[0]);
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage\n"); return 1; }
    N = atoi(argv[1]);
    int d0 = -1, tot = 0, sum = 0;
    for (int i = 2; i < argc; i++) {
        if (!strcmp(argv[i], "-1")) opt_first = 1;
        else if (!strcmp(argv[i], "-c")) opt_code = 1;
        else if (!strcmp(argv[i], "-f")) opt_faces = 1;
        else if (!strcmp(argv[i], "-s")) d0 = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-p")) { sp_res = atoi(argv[++i]); sp_mod = atoi(argv[++i]); sp_D = atoi(argv[++i]); }
        else { int d, c; sscanf(argv[i], "%d:%d", &d, &c); rem[d] += c; tot += c; sum += c * d; }
    }
    if (tot != N || sum != 6 * N - 12 || N > MAXN) { fprintf(stderr, "bad sequence tot=%d sum=%d\n", tot, sum); printf("RESULT n=%d INVALID\n", N); return 0; }
    if (d0 < 0) for (int d = 3; d <= MAXD; d++) if (rem[d]) d0 = d;
    if (!rem[d0]) { fprintf(stderr, "d0 not present\n"); return 1; }
    memset(used, -1, sizeof used);
    /* vertex 0 of degree d0, first neighbour vertex 1 (new); fill around 0 */
    D[0] = d0; rem[d0]--; created = 1;
    for (int d = 3; d <= MAXD && !stopflag; d++) {
        if (!rem[d]) continue;
        D[1] = d; rem[d]--; created = 2;
        int ps[1] = {1}, pe[1] = {1};
        /* path "1" has no edges yet: fill from prev=1, close back to 1 */
        fill(0, 1, ps, pe, 1, 1);
        rem[d]++; created = 1;
    }
    printf("RESULT n=%d labelled_solutions=%lld nodes=%lld%s part=%d/%d depth=%d splitnodes=%lld\n", N, nsol, nodes, opt_first ? " (stop at first)" : "", sp_res, sp_mod, sp_D, sp_cnt);
    if (getenv("VGEN_HITS")) for (int i=0;i<64;i++) if (sp_hits[i]) fprintf(stderr,"depth %d calls %lld\n",i,sp_hits[i]);
    return 0;
}
