/* tri_seq.c with a prescribed start: env INIT="a,b,c a,b,c ..." (connected set of triangles, labels 0..nv-1)
 * replaces the start wheel; env STOP1 stops after the first solution.  Otherwise identical.
 * Independent exhaustive search: triangle-by-triangle gluing.
 * State: a connected pure 2-complex of labelled triangles (subcomplex of the target).
 * Step: pick an open edge {x,a} (in exactly 1 triangle {x,a,p}); branch on the third
 * vertex w of the other triangle: every existing label w, or a fresh label nv.
 * Usage: tri_seq N d1:c1 d2:c2 ...   (sphere triangulations with exactly c_i vertices of degree d_i; prints degree sequence [+ faces if FACES is set])
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define MAXN 64
int N, HI, NHI, NLO, nv;
int TG[MAXN+2], TC[MAXN], GE[MAXN+2], CL[MAXN];  /* target #deg>=k, target count of deg d, current #deg>=k, closed count */
uint64_t tri[MAXN][MAXN];
int cnt[MAXN][MAXN], deg[MAXN], nt[MAXN];
int nhi, nclo;            /* #vertices with deg>=6 ; #closed vertices with deg 5 */
int T[400][3], ntri, nedges;
long long nodes, sols;

static int pathlen_closes(int x, int y, int z, int *L) {
  /* in link(x), walk from y (which has link-degree 1) to the other end; return 1 if end==z */
  int prev = -1, cur = y, len = 1;
  for (;;) {
    uint64_t b = tri[x][cur];
    int nx = -1;
    while (b) { int c = __builtin_ctzll(b); b &= b - 1; if (c != prev) { nx = c; break; } }
    if (nx < 0) break;
    prev = cur; cur = nx; len++;
    if (len > MAXN) break;
  }
  *L = len;
  return cur == z;
}

/* check legality of adding triangle {a,b,c}; does not modify */
static int legal(int a, int b, int c) {
  if (tri[a][b] >> c & 1) return 0;
  if (cnt[a][b] >= 2 || cnt[a][c] >= 2 || cnt[b][c] >= 2) return 0;
  int v[3] = {a, b, c};
  int dnhi = 0, dclo = 0;
  for (int i = 0; i < 3; i++) {
    int x = v[i], y = v[(i + 1) % 3], z = v[(i + 2) % 3];
    if (nt[x] > 0 && nt[x] == deg[x]) return 0;   /* closed vertex takes no more */
    int nd = deg[x] + (cnt[x][y] == 0) + (cnt[x][z] == 0);
    if (nd > HI) return 0;
    for (int k = deg[x] + 1; k <= nd; k++) if (GE[k] + 1 > TG[k]) return 0;
    if (cnt[x][y] == 1 && cnt[x][z] == 1) {
      int L;
      if (pathlen_closes(x, y, z, &L)) {
        if (L != deg[x]) return 0;          /* cycle in link must be the whole link */
        if (deg[x] < 5 || CL[deg[x]] + 1 > TC[deg[x]]) return 0;
      }
    }
  }
  (void)dnhi; (void)dclo;
  /* sphere: at most 2N-4 faces and 3N-6 edges (higher genus needs more) */
  if (ntri + 1 > 2 * N - 4) return 0;
  int ne = 0; for (int i = 0; i < 3; i++) ne += (cnt[v[i]][v[(i+1)%3]] == 0);
  if (nedges + ne > 3 * N - 6) return 0;
  return 1;
}

static int isclosed(int x) { return nt[x] == deg[x]; }

static void add(int a, int b, int c) {
  int v[3] = {a, b, c};
  for (int i = 0; i < 3; i++) {
    int x = v[i], y = v[(i + 1) % 3], z = v[(i + 2) % 3];
    int nd = deg[x] + (cnt[x][y] == 0) + (cnt[x][z] == 0);
    for (int k = deg[x] + 1; k <= nd; k++) GE[k]++;
  }
  for (int i = 0; i < 3; i++) {
    int x = v[i], y = v[(i + 1) % 3];
    if (cnt[x][y] == 0) { deg[x]++; deg[y]++; nedges++; }
    cnt[x][y]++; cnt[y][x]++;
  }
  for (int i = 0; i < 3; i++) {
    int x = v[i], y = v[(i + 1) % 3], z = v[(i + 2) % 3];
    tri[x][y] |= 1ull << z; tri[y][x] |= 1ull << z;
    nt[x]++;
    if (isclosed(x)) CL[deg[x]]++;
  }
  T[ntri][0] = a; T[ntri][1] = b; T[ntri][2] = c; ntri++;
}
static void del(int a, int b, int c) {
  int v[3] = {a, b, c};
  ntri--;
  for (int i = 0; i < 3; i++) {
    int x = v[i], y = v[(i + 1) % 3], z = v[(i + 2) % 3];
    if (isclosed(x)) CL[deg[x]]--;
    nt[x]--;
    tri[x][y] &= ~(1ull << z); tri[y][x] &= ~(1ull << z);
  }
  for (int i = 0; i < 3; i++) {
    int x = v[i], y = v[(i + 1) % 3];
    cnt[x][y]--; cnt[y][x]--;
    if (cnt[x][y] == 0) { deg[x]--; deg[y]--; nedges--; }
  }
  for (int i = 0; i < 3; i++) {
    int x = v[i], y = v[(i + 1) % 3], z = v[(i + 2) % 3];
    int nd = deg[x] + (cnt[x][y] == 0) + (cnt[x][z] == 0);
    for (int k = deg[x] + 1; k <= nd; k++) GE[k]--;
  }
}

static void rec(void) {
  nodes++;
  int best = -1;
  for (int x = 0; x < nv; x++)
    if (!isclosed(x)) {
      if (best < 0 || nt[x] > nt[best] || (nt[x] == nt[best] && deg[x] > deg[best])) best = x;
    }
  if (best < 0) {
    /* closed surface */
    if (nv == N && ntri == 2 * N - 4) {
      sols++;
      int h[MAXN]={0}; for (int x=0;x<nv;x++) h[deg[x]]++;
      for (int d=5; d<MAXN; d++) if (h[d]) printf("%d^%d ", d, h[d]);
      if (getenv("FACES")) { printf("| "); for (int i = 0; i < ntri; i++) printf("%d,%d,%d ", T[i][0], T[i][1], T[i][2]); }
      printf("\n"); fflush(stdout);
      if (getenv("STOP1")) exit(0);
    }
    return;
  }
  int x = best, a = -1;
  for (int y = 0; y < nv; y++) if (cnt[x][y] == 1) { a = y; break; }
  uint64_t pb = tri[x][a]; int p = __builtin_ctzll(pb);
  for (int w = 0; w < nv; w++) {
    if (w == x || w == a || w == p) continue;
    if (!legal(x, a, w)) continue;
    add(x, a, w); rec(); del(x, a, w);
  }
  if (nv < N) {
    int w = nv;
    deg[w] = 0; nt[w] = 0;
    for (int i = 0; i < MAXN; i++) { cnt[w][i] = cnt[i][w] = 0; tri[w][i] = tri[i][w] = 0; }
    nv++;
    if (legal(x, a, w)) { add(x, a, w); rec(); del(x, a, w); }
    nv--;
  }
}

int main(int argc, char **argv) {
  N = atoi(argv[1]); HI = 0; NHI = 0; NLO = N;
  int tot = 0, sum = 0;
  for (int i = 2; i < argc; i++) { int d, c; sscanf(argv[i], "%d:%d", &d, &c); TC[d] = c; tot += c; sum += c * (6 - d); if (d > HI) HI = d; }
  if (tot != N || sum != 12) { fprintf(stderr, "bad sequence (n=%d, sum(6-d)=%d)\n", tot, sum); return 1; }
  for (int k = MAXN; k >= 0; k--) TG[k] = TG[k+1] + (k < MAXN ? TC[k] : 0);
  memset(tri, 0, sizeof tri); memset(cnt, 0, sizeof cnt);
  char *ini = getenv("INIT");
  if (ini) {
    nv = 0; int a, b, c, off; char *p = ini;
    int L[400][3], nl = 0;
    while (sscanf(p, "%d,%d,%d%n", &a, &b, &c, &off) == 3) { L[nl][0]=a; L[nl][1]=b; L[nl][2]=c; nl++; p += off;
      if (a + 1 > nv) nv = a + 1; if (b + 1 > nv) nv = b + 1; if (c + 1 > nv) nv = c + 1; }
    for (int i = 0; i < nl; i++) { if (!legal(L[i][0], L[i][1], L[i][2])) { fprintf(stderr, "bad start triangle %d\n", i); return 1; } add(L[i][0], L[i][1], L[i][2]); }
  } else {
  /* start, as in tri.c: the full wheel around vertex 0, which has the largest degree in the sequence */
    int d0 = HI; nv = d0 + 1;
    for (int i = 0; i < d0; i++) { if (!legal(0, 1 + i, 1 + (i + 1) % d0)) { fprintf(stderr, "bad start\n"); return 1; } add(0, 1 + i, 1 + (i + 1) % d0); }
  }
  rec();
  fprintf(stderr, "N=%d HI=%d NHI=%d nodes=%lld labelled_solutions=%lld\n", N, HI, NHI, nodes, sols);
  return 0;
}
