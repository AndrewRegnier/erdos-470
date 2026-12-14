#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
typedef uint64_t U;
typedef __uint128_t W;
typedef unsigned _BitInt(320) Z;
typedef struct { U x,s; } H;
static int cmp(const void *i,const void *j){
 const H *a=i,*b=j; W l=(W)a->s*b->x,r=(W)b->s*a->x;
 return (l<r)-(l>r);
}
static void show(Z x){if(x>=10)show(x/10);putchar('0'+(int)(x%10));}
static U gcd(U a,U b){while(b){U t=a%b;a=b;b=t;}return a;}
static int prime(U p){for(U j=2;j*j<=p;j++)if(p%j==0)return 0;return p>1;}
enum {n=130, N=11358880};
static void gen(H *v,U *p){
 int k=0;
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)for(int a=0;a<j;a++)for(int b=0;b<a;b++)
  v[k++]=(H){p[i]*p[j]*p[a]*p[b],(p[i]+1)*(p[j]+1)*(p[a]+1)*(p[b]+1)};
 assert(k==N);qsort(v,N,sizeof(H),cmp);
}
int main(int argc,char **argv){
 assert(argc==2);
 int id=atoi(argv[1]);assert(id>=0&&id<4);
 U C0[]={3,75,81,25},S0[]={4,124,121,31},first[]={11,13,7,7},add[]={5,6,6,16},target[]={6,2,2,2};
 U D=target[id],P[n],Q[n],gaps[]={7,4,3,4},G=gaps[id];
 Z C=C0[id],S=S0[id];
 for(U p=first[id],i=0,j=0;j<2*n;p+=2){
  assert(p<10000);
  if(!prime(p)||S%p==0||D%gcd(C%(p+1),p+1)!=0)continue;
  if(i<add[id]){C*=p;S*=p+1;i++;printf("%lu ",p);}
  else {if(j%2)Q[j/2]=p;else P[j/2]=p;j++;}
 }
 printf(" core ");show(C);printf(" sigma ");show(S);printf(" tail %lu..%lu\n",P[0],Q[n-1]);
 assert(C<((Z)1<<110)&&S<2*C);
 H *A=malloc(sizeof(H)*N),*B=malloc(sizeof(H)*N);
 long double *w=calloc(N+1,sizeof(long double));assert(A&&B&&w);
 gen(A,P);gen(B,Q);
 U mb=UINT64_MAX;
 for(int i=N-1;i>=0;i--){w[i]=w[i+1]+1.L/B[i].x;if(B[i].x<mb)mb=B[i].x;}
 int j=N,l[2]={N,N},h[2]={N,N};U pairs[2]={0},pos=0,checks=0,ba=0,bb=0;
 long double score[2]={0}; Z best=0;
 for(int i=0;i<N;i++){
  Z x=2*C*A[i].x,s=S*A[i].s;
  
  // A index decreases, so the boundary retreats. Locate it from the previous row.
  while(j>0&&x*B[j-1].x>s*B[j-1].s)j--;
  while(j<N&&x*B[j].x<=s*B[j].s)j++;
  pos+=N-j;
  for(int k=j;k<N;k++){
   H b=B[k];Z d=x*b.x-s*b.s;assert(d);checks++;
   if(!best||d<best){best=d;ba=A[i].x;bb=b.x;}
   if(d<G){printf("CANDIDATE %lu %lu ",A[i].x,b.x);show(d);puts("");}
   if(d*mb>=(best>G?best:G)*b.x)break;
  }
  for(int t=0;t<2;t++){
   U L=t?1000000:100000;
   while(l[t]>0){H b=B[l[t]-1];Z y=s*b.s,z=x*b.x;if(y*L>z*(L+1))break;l[t]--;}
   while(h[t]>0){H b=B[h[t]-1];Z y=s*b.s,z=x*b.x;if(y*L>=z*(L-1))break;h[t]--;}
   assert(h[t]>=l[t]);pairs[t]+=h[t]-l[t];
   score[t]+=(w[l[t]]-w[h[t]])*L/(2.L*(long double)x);
  }
 }
 printf("grid %d total %lu deficient %lu checks %lu min ",id,(U)N*N,pos,checks);show(best);
 printf(" at %lu %lu\n",ba,bb);
 for(int t=0;t<2;t++)printf("band %d count %lu score %.9Le\n",t,pairs[t],score[t]);
}
