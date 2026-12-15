/* Referee's independent generator: all simplicial sphere triangulations on N vertices
   with min degree >= 5.  Start: one labelled triangle {0,1,2}.  Step: lowest-labelled
   non-closed vertex x, its open edge {x,a} with smallest a; branch over third vertex w.
   Prunes: closed vertex accepts nothing; link cycle must use all neighbours and deg>=5;
   deg <= N-7; faces <= 2N-4; edges <= 3N-6; excess bound 12 + sum max(0,deg-6) + #(deg>=6) <= N. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define M 32
int N, nv, nf, ne;
int F[200][3];
unsigned char ec[M][M];        /* number of faces on edge */
int dg[M], fc[M];              /* degree, faces at vertex */
long long sols, nodes;

static int infaces(int a,int b,int c){ for(int i=0;i<nf;i++){int*f=F[i]; int s=(f[0]==a||f[1]==a||f[2]==a)+(f[0]==b||f[1]==b||f[2]==b)+(f[0]==c||f[1]==c||f[2]==c); if(s==3) return 1;} return 0; }
static int closed(int v){ return fc[v]>0 && fc[v]==dg[v]; }
/* walk link of v from u (an endpoint) ; return other endpoint and number of vertices */
static int walk(int v,int u,int *len){
  int prev=-1,cur=u,L=1;
  for(;;){ int nx=-1;
    for(int i=0;i<nf;i++){ int*f=F[i]; int hv=(f[0]==v||f[1]==v||f[2]==v), hc=(f[0]==cur||f[1]==cur||f[2]==cur);
      if(hv&&hc){ int o=f[0]+f[1]+f[2]-v-cur; if(o!=prev){nx=o;break;} } }
    if(nx<0) break; prev=cur; cur=nx; L++; if(L>M) break; }
  *len=L; return cur;
}
static int ok_add(int a,int b,int c){
  int v[3]={a,b,c};
  if(infaces(a,b,c)) return 0;
  if(ec[a][b]>=2||ec[b][c]>=2||ec[a][c]>=2) return 0;
  if(nf+1>2*N-4) return 0;
  int newe=(ec[a][b]==0)+(ec[b][c]==0)+(ec[a][c]==0);
  if(ne+newe>3*N-6) return 0;
  int nd[3];
  for(int i=0;i<3;i++){int x=v[i],y=v[(i+1)%3],z=v[(i+2)%3];
    if(closed(x)) return 0;
    nd[i]=dg[x]+(ec[x][y]==0)+(ec[x][z]==0);
    if(nd[i]>7) return 0;
    if(ec[x][y]==1&&ec[x][z]==1){ int L; int e=walk(x,y,&L); if(e==z){ if(L!=dg[x]||dg[x]<5||dg[x]==6) return 0; } }
  }
  /* excess bound */
  int X=0,H=0;
  for(int u=0;u<nv;u++){ int d=dg[u]; for(int i=0;i<3;i++) if(v[i]==u) d=nd[i]; if(d>6) X+=d-6; if(d>=6) H++; }
  if(12+X+H>N) return 0;
  return 1;
}
static void add(int a,int b,int c){ int v[3]={a,b,c};
  for(int i=0;i<3;i++){int x=v[i],y=v[(i+1)%3]; if(ec[x][y]==0){dg[x]++;dg[y]++;ne++;} ec[x][y]++;ec[y][x]++; fc[x]++;}
  F[nf][0]=a;F[nf][1]=b;F[nf][2]=c;nf++; }
static void rem(void){ nf--; int v[3]={F[nf][0],F[nf][1],F[nf][2]};
  for(int i=0;i<3;i++){int x=v[i],y=v[(i+1)%3]; ec[x][y]--;ec[y][x]--; if(ec[x][y]==0){dg[x]--;dg[y]--;ne--;} fc[x]--;} }
static void rec(void){
  nodes++;
  int x=-1; for(int u=0;u<nv;u++) if(!closed(u)){x=u;break;}
  if(x<0){ if(nv==N&&nf==2*N-4){ sols++; for(int i=0;i<nf;i++) printf("%d,%d,%d ",F[i][0],F[i][1],F[i][2]); printf("\n"); } return; }
  int a=-1; for(int u=0;u<nv;u++) if(ec[x][u]==1){a=u;break;}
  if(a<0){ fprintf(stderr,"BUG: open vertex without open edge\n"); exit(1); }
  int p=-1; for(int i=0;i<nf;i++){int*f=F[i]; int hx=(f[0]==x||f[1]==x||f[2]==x),ha=(f[0]==a||f[1]==a||f[2]==a); if(hx&&ha){p=f[0]+f[1]+f[2]-x-a;break;}}
  for(int w=0;w<nv;w++){ if(w==x||w==a||w==p) continue; if(ok_add(x,a,w)){add(x,a,w);rec();rem();} }
  if(nv<N){ int w=nv; dg[w]=0;fc[w]=0; for(int i=0;i<M;i++){ec[w][i]=ec[i][w]=0;} nv++;
    if(ok_add(x,a,w)){add(x,a,w);rec();rem();} nv--; }
}
int main(int argc,char**argv){ N=atoi(argv[1]); if(N>M-1) return 1;
  memset(ec,0,sizeof ec); nv=3; add(0,1,2); rec();
  fprintf(stderr,"N=%d nodes=%lld labelled=%lld\n",N,nodes,sols); return 0; }
