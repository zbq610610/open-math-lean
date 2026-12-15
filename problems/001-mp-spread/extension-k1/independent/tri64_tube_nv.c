/* Independent exhaustive search: triangle-by-triangle gluing.
 * State: a connected pure 2-complex of labelled triangles (subcomplex of the target).
 * Step: pick an open edge {x,a} (in exactly 1 triangle {x,a,p}); branch on the third
 * vertex w of the other triangle: every existing label w, or a fresh label nv.
 * Usage: tri N HI NHI   (degrees allowed: 5 and HI; exactly NHI vertices of degree HI)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define MAXN 64
int N, HI, NHI, NLO, nv;
uint64_t tri[MAXN][MAXN];
int cnt[MAXN][MAXN], deg[MAXN], nt[MAXN];
int nhi, nclo;            /* #vertices with deg>=6 ; #closed vertices with deg 5 */
int T[400][3], ntri;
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
    if (deg[x] < 6 && nd >= 6) dnhi++;
    if (cnt[x][y] == 1 && cnt[x][z] == 1) {
      int L;
      if (pathlen_closes(x, y, z, &L)) {
        if (L != deg[x]) return 0;          /* cycle in link must be the whole link */
        if (deg[x] != 5 && deg[x] != HI) return 0;
        if (deg[x] == 5) dclo++;
      }
    }
  }
  if (nhi + dnhi > NHI) return 0;
  if (nclo + dclo > NLO) return 0;
  return 1;
}

static int isclosed(int x) { return nt[x] == deg[x]; }

static void add(int a, int b, int c) {
  int v[3] = {a, b, c};
  for (int i = 0; i < 3; i++) {
    int x = v[i], y = v[(i + 1) % 3], z = v[(i + 2) % 3];
    if (deg[x] < 6 && deg[x] + (cnt[x][y] == 0) + (cnt[x][z] == 0) >= 6) nhi++;
  }
  for (int i = 0; i < 3; i++) {
    int x = v[i], y = v[(i + 1) % 3];
    if (cnt[x][y] == 0) { deg[x]++; deg[y]++; }
    cnt[x][y]++; cnt[y][x]++;
  }
  for (int i = 0; i < 3; i++) {
    int x = v[i], y = v[(i + 1) % 3], z = v[(i + 2) % 3];
    tri[x][y] |= 1ull << z; tri[y][x] |= 1ull << z;
    nt[x]++;
    if (isclosed(x) && deg[x] == 5) nclo++;
  }
  T[ntri][0] = a; T[ntri][1] = b; T[ntri][2] = c; ntri++;
}
static void del(int a, int b, int c) {
  int v[3] = {a, b, c};
  ntri--;
  for (int i = 0; i < 3; i++) {
    int x = v[i], y = v[(i + 1) % 3], z = v[(i + 2) % 3];
    if (isclosed(x) && deg[x] == 5) nclo--;
    nt[x]--;
    tri[x][y] &= ~(1ull << z); tri[y][x] &= ~(1ull << z);
  }
  for (int i = 0; i < 3; i++) {
    int x = v[i], y = v[(i + 1) % 3];
    cnt[x][y]--; cnt[y][x]--;
    if (cnt[x][y] == 0) { deg[x]--; deg[y]--; }
  }
  for (int i = 0; i < 3; i++) {
    int x = v[i], y = v[(i + 1) % 3], z = v[(i + 2) % 3];
    if (deg[x] < 6 && deg[x] + (cnt[x][y] == 0) + (cnt[x][z] == 0) >= 6) nhi--;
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
    int c5 = 0, c7 = 0;
    for (int x = 0; x < nv; x++) { if (deg[x] == 5) c5++; else if (deg[x] == HI) c7++; else return; }
    if (nv == N && c7 == NHI && c5 == NLO) {
      sols++;
      for (int i = 0; i < ntri; i++) printf("%d,%d,%d ", T[i][0], T[i][1], T[i][2]);
      printf("\n");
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
  N = atoi(argv[1]); HI = atoi(argv[2]); NHI = atoi(argv[3]); NLO = N - NHI;
  memset(tri, 0, sizeof tri); memset(cnt, 0, sizeof cnt);
  /* start from the k=1 tube: rings {0..3},{4..7},{8..11}, faces read from stdin */
  nv = atoi(argv[4]);
  int a,b,c,k=0;
  while (scanf("%d %d %d",&a,&b,&c)==3) { if(!legal(a,b,c)){fprintf(stderr,"illegal start face\n");return 1;} add(a,b,c); k++; }
  fprintf(stderr,"start faces %d\n",k);
  rec();
  fprintf(stderr, "N=%d HI=%d NHI=%d nodes=%lld labelled_solutions=%lld\n", N, HI, NHI, nodes, sols);
  return 0;
}
