/* Independent verifier: simple plane triangulation, min degree >= 5, degree stats.
 * Input (stdin): "<declared_n> <num_darts>" then num_darts triples "x y z".
 *   declared_n may be -1 if unknown.
 * Method (no rotation systems, no reliance on Euler alone):
 *  A. Dart sanity: x,y,z distinct; each oriented triangle class (up to cyclic
 *     rotation) occurs as exactly its 3 rotations, each exactly once.
 *  B. Face list = one representative per class. No two faces share the same
 *     vertex set (no duplicated / doubly-oriented faces).
 *  C. Edge check: every undirected edge lies in exactly 2 faces, and every
 *     directed edge (u->v) occurs in exactly one face  => closed oriented
 *     pseudo-surface, coherently oriented.
 *  D. Vertex links: for each vertex v, link edges {a,b} (from faces vab) form
 *     ONE cycle: every link vertex has link-degree 2 and the link is connected.
 *     => closed 2-manifold.  deg(v) = |link vertices| = #faces at v; the graph
 *     is simple by construction (vertex-pair edges, no loops).
 *  E. Connectivity of the 1-skeleton (BFS), labels must be exactly 0..n-1.
 *  F1. Euler characteristic V-E+F == 2 (connected closed orientable => sphere).
 *  F2. Independent sphere test, no Euler: delete one face, then greedily
 *     collapse (remove any triangle having a free edge, i.e. edge in exactly
 *     one remaining triangle). In dimension 2 greedy collapsing is complete.
 *     If all triangles vanish, the remaining graph must be a tree (connected,
 *     E' = V-1) -> punctured surface is collapsible/contractible -> sphere.
 *  Both F1 and F2 must agree; we require both.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXV 1024
#define MAXF 20000

static int nd, darts[3 * MAXF * 3];
static int F, face[MAXF][3];
static int V;
static unsigned short ecount[MAXV][MAXV]; /* undirected count, stored [min][max] */
static unsigned char dcount[MAXV][MAXV];  /* directed count */

static int cmpi(const void *a, const void *b) { return (*(int *)a) - (*(int *)b); }

static void canon(int *t, int *c) { /* rotate so smallest first */
    int k = 0;
    if (t[1] < t[k]) k = 1;
    if (t[2] < t[k]) k = 2;
    c[0] = t[k]; c[1] = t[(k + 1) % 3]; c[2] = t[(k + 2) % 3];
}

#define FAIL(...) do { printf("FAIL: "); printf(__VA_ARGS__); printf("\n"); return 1; } while (0)

int main(void) {
    int declared;
    if (scanf("%d %d", &declared, &nd) != 2) FAIL("bad header");
    if (nd <= 0 || nd > 3 * MAXF) FAIL("bad dart count %d", nd);
    int maxlab = -1, minlab = 1 << 30;
    for (int i = 0; i < nd; i++) {
        for (int j = 0; j < 3; j++) {
            if (scanf("%d", &darts[3 * i + j]) != 1) FAIL("short input");
            int x = darts[3 * i + j];
            if (x > maxlab) maxlab = x;
            if (x < minlab) minlab = x;
        }
    }
    if (minlab < 0 || maxlab >= MAXV) FAIL("labels out of range [%d,%d]", minlab, maxlab);
    V = maxlab + 1;

    /* A. dart sanity */
    if (nd % 3) FAIL("dart count %d not divisible by 3", nd);
    /* sort darts lexicographically by canonical then exact */
    int (*key)[6] = malloc(sizeof(int[6]) * nd);
    for (int i = 0; i < nd; i++) {
        int *t = &darts[3 * i];
        if (t[0] == t[1] || t[1] == t[2] || t[0] == t[2]) FAIL("degenerate dart %d %d %d", t[0], t[1], t[2]);
        canon(t, key[i]);
        key[i][3] = t[0]; key[i][4] = t[1]; key[i][5] = t[2];
    }
    /* simple insertion-ish: qsort with lexicographic comparator */
    int cmp6(const void *a, const void *b) {
        const int *x = a, *y = b;
        for (int k = 0; k < 6; k++) if (x[k] != y[k]) return x[k] < y[k] ? -1 : 1;
        return 0;
    }
    qsort(key, nd, sizeof(int[6]), cmp6);
    F = 0;
    for (int i = 0; i < nd;) {
        int j = i;
        while (j < nd && key[j][0] == key[i][0] && key[j][1] == key[i][1] && key[j][2] == key[i][2]) j++;
        if (j - i != 3) FAIL("oriented face (%d %d %d) appears %d times (need 3 rotations)", key[i][0], key[i][1], key[i][2], j - i);
        /* the three must be the three distinct rotations */
        for (int a = i; a < j; a++)
            for (int b = a + 1; b < j; b++)
                if (key[a][3] == key[b][3] && key[a][4] == key[b][4] && key[a][5] == key[b][5])
                    FAIL("duplicate dart %d %d %d", key[a][3], key[a][4], key[a][5]);
        if (F >= MAXF) FAIL("too many faces");
        face[F][0] = key[i][0]; face[F][1] = key[i][1]; face[F][2] = key[i][2];
        F++;
        i = j;
    }
    free(key);

    /* B. no two faces with same vertex set */
    {
        int (*s)[3] = malloc(sizeof(int[3]) * F);
        for (int f = 0; f < F; f++) { memcpy(s[f], face[f], sizeof(int[3])); qsort(s[f], 3, sizeof(int), cmpi); }
        int cmp3(const void *a, const void *b) {
            const int *x = a, *y = b;
            for (int k = 0; k < 3; k++) if (x[k] != y[k]) return x[k] < y[k] ? -1 : 1;
            return 0;
        }
        qsort(s, F, sizeof(int[3]), cmp3);
        for (int f = 1; f < F; f++)
            if (!cmp3(s[f], s[f - 1])) FAIL("two faces on vertex set {%d,%d,%d}", s[f][0], s[f][1], s[f][2]);
        free(s);
    }

    /* C. edge incidences */
    int E = 0;
    for (int f = 0; f < F; f++)
        for (int k = 0; k < 3; k++) {
            int u = face[f][k], v = face[f][(k + 1) % 3];
            int a = u < v ? u : v, b = u < v ? v : u;
            if (ecount[a][b] == 0) E++;
            ecount[a][b]++;
            dcount[u][v]++;
        }
    for (int a = 0; a < V; a++)
        for (int b = a + 1; b < V; b++) {
            if (ecount[a][b] && ecount[a][b] != 2) FAIL("edge %d-%d in %d faces", a, b, ecount[a][b]);
            if (ecount[a][b] && (dcount[a][b] != 1 || dcount[b][a] != 1))
                FAIL("edge %d-%d not coherently oriented (%d,%d)", a, b, dcount[a][b], dcount[b][a]);
        }

    /* D. links + degrees */
    static int deg[MAXV], present[MAXV];
    static int lk[MAXV][2], lkd[MAXV], lkvis[MAXV];
    for (int v = 0; v < V; v++) {
        int nf = 0, nlv = 0;
        for (int w = 0; w < V; w++) { lkd[w] = 0; lkvis[w] = 0; }
        for (int f = 0; f < F; f++)
            for (int k = 0; k < 3; k++)
                if (face[f][k] == v) {
                    int a = face[f][(k + 1) % 3], b = face[f][(k + 2) % 3];
                    nf++;
                    if (lkd[a] >= 2 || lkd[b] >= 2) FAIL("link of %d: vertex with link-degree >2", v);
                    lk[a][lkd[a]++] = b; lk[b][lkd[b]++] = a;
                }
        if (nf == 0) { present[v] = 0; continue; }
        present[v] = 1;
        int start = -1;
        for (int w = 0; w < V; w++) if (lkd[w]) { nlv++; start = w; if (lkd[w] != 2) FAIL("link of %d: vertex %d has link-degree %d", v, w, lkd[w]); }
        /* walk the cycle */
        int prev = -1, cur = start, len = 0;
        do {
            lkvis[cur] = 1; len++;
            int nx = (lk[cur][0] != prev) ? lk[cur][0] : lk[cur][1];
            if (lk[cur][0] == lk[cur][1]) FAIL("link of %d: double link edge", v);
            prev = cur; cur = nx;
        } while (cur != start && len <= nlv);
        if (len != nlv) FAIL("link of %d is not a single cycle (%d of %d)", v, len, nlv);
        if (nf != nlv) FAIL("link of %d: %d edges vs %d vertices", v, nf, nlv);
        /* graph degree from edge set must equal link size */
        int gd = 0;
        for (int w = 0; w < V; w++) if (w != v && ecount[v < w ? v : w][v < w ? w : v]) gd++;
        if (gd != nlv) FAIL("vertex %d: graph degree %d != link size %d", v, gd, nlv);
        deg[v] = nlv;
    }
    for (int v = 0; v < V; v++) if (!present[v]) FAIL("label %d unused (labels not 0..n-1)", v);
    int n = V;
    if (declared >= 0 && declared != n) FAIL("declared n=%d but found %d vertices", declared, n);

    /* E. connectivity */
    {
        static int seen[MAXV], q[MAXV];
        int h = 0, t = 0; memset(seen, 0, sizeof seen);
        seen[0] = 1; q[t++] = 0;
        while (h < t) { int u = q[h++]; for (int w = 0; w < V; w++) if (!seen[w] && ecount[u < w ? u : w][u < w ? w : u]) { seen[w] = 1; q[t++] = w; } }
        if (t != V) FAIL("graph disconnected (%d of %d reached)", t, V);
    }

    /* F1. Euler */
    int chi = V - E + F;
    /* F2. collapse test */
    int collapse_ok;
    {
        static unsigned short ec2[MAXV][MAXV];
        static int alive[MAXF];
        for (int a = 0; a < V; a++) for (int b = 0; b < V; b++) ec2[a][b] = ecount[a][b];
        for (int f = 0; f < F; f++) alive[f] = 1;
        int remaining = F;
#define EC(u, v) ec2[(u) < (v) ? (u) : (v)][(u) < (v) ? (v) : (u)]
        alive[0] = 0; remaining--;
        for (int k = 0; k < 3; k++) EC(face[0][k], face[0][(k + 1) % 3])--;
        int progress = 1;
        while (progress && remaining) {
            progress = 0;
            for (int f = 0; f < F; f++) if (alive[f]) {
                int freeedge = -1;
                for (int k = 0; k < 3; k++) if (EC(face[f][k], face[f][(k + 1) % 3]) == 1) { freeedge = k; break; }
                if (freeedge >= 0) {
                    alive[f] = 0; remaining--; progress = 1;
                    for (int k = 0; k < 3; k++) {
                        int u = face[f][k], v = face[f][(k + 1) % 3];
                        if (k == freeedge) EC(u, v) = 0; /* edge collapsed with the triangle */
                        else EC(u, v)--;
                        if (k != freeedge && EC(u, v) == 0) EC(u, v) = 0xFFFF; /* edge survives as bare 1-cell */
                    }
                }
            }
        }
        /* bare edges are marked 0xFFFF; count them */
        int Ep = 0;
        for (int a = 0; a < V; a++) for (int b = a + 1; b < V; b++) if (ec2[a][b] == 0xFFFF) Ep++;
        /* a 1-dim complex on V vertices (all vertices remain: collapsing a
           triangle through a free edge removes no vertex) is contractible iff
           it is a tree; connectivity of the remaining graph: */
        int tree = 0;
        if (remaining == 0 && Ep == V - 1) {
            static int seen[MAXV], q[MAXV];
            int h = 0, t = 0; memset(seen, 0, sizeof seen); seen[0] = 1; q[t++] = 0;
            while (h < t) { int u = q[h++]; for (int w = 0; w < V; w++) if (!seen[w] && ec2[u < w ? u : w][u < w ? w : u] == 0xFFFF) { seen[w] = 1; q[t++] = w; } }
            tree = (t == V);
        }
        collapse_ok = (remaining == 0 && tree);
        printf("info: V=%d E=%d F=%d chi=%d collapse(remaining=%d, bare_edges=%d, tree=%d)\n", V, E, F, chi, remaining, Ep, tree);
    }
    if (chi != 2) FAIL("Euler characteristic %d != 2 (not a sphere)", chi);
    if (!collapse_ok) FAIL("punctured surface not collapsible (not a sphere)");

    /* degree stats */
    int mind = 1 << 30, maxd = 0;
    static int hist[MAXV];
    for (int v = 0; v < V; v++) { hist[deg[v]]++; if (deg[v] < mind) mind = deg[v]; if (deg[v] > maxd) maxd = deg[v]; }
    int rep = 0;
    for (int d = 0; d <= maxd; d++) if (hist[d] > rep) rep = hist[d];
    int target = (n + 12 + 2) / 3; if (target < 12) target = 12;
    printf("n=%d degdist={", n);
    int first = 1;
    for (int d = 0; d <= maxd; d++) if (hist[d]) { printf("%s%d:%d", first ? "" : ", ", d, hist[d]); first = 0; }
    printf("} mindeg=%d rep=%d target=%d\n", mind, rep, target);
    if (mind < 5) FAIL("minimum degree %d < 5", mind);
    printf("OK sphere_triangulation=yes mindeg>=5 rep==target:%s rep<=target:%s\n", rep == target ? "yes" : "no", rep <= target ? "yes" : "no");
    return 0;
}
