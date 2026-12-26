// Annealing, cost = #distinct square values attained as nonempty subset sum.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int n,K,A[32],issq[100000];
static unsigned long long rngstate;
static unsigned rnd(void){rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17;return rngstate>>32;}
#define W 64
static int cost(void){
    unsigned long long B[W]={0},C[W]; B[0]=1;
    for(int i=0;i<n;i++){int a=A[i],ws=a/64,bs=a%64;
        for(int w=0;w<W;w++)C[w]=B[w];
        for(int w=W-1;w>=0;w--){unsigned long long v=0;
            if(w-ws>=0){v=C[w-ws]<<bs; if(bs&&w-ws-1>=0)v|=C[w-ws-1]>>(64-bs);}
            B[w]|=v;}}
    int c=0; for(int t=1;t*t<=n*K;t++){int s=t*t; if(B[s/64]>>(s%64)&1)c++;}
    return c;
}
int main(int argc,char**argv){
    n=atoi(argv[1]);K=atoi(argv[2]);long iters=atol(argv[3]);
    rngstate=strtoull(argv[4],0,10)|1;
    int restarts=argc>5?atoi(argv[5]):1000;
    for(int i=1;i*i<100000;i++)issq[i*i]=1;
    int best=1<<30,bestA[32];
    for(int restart=0;restart<restarts;restart++){
        int used[10000]={0};used[K]=1;A[n-1]=K;
        for(int i=0;i<n-1;i++){int v;do{v=2+rnd()%(K-1);}while(used[v]||issq[v]);used[v]=1;A[i]=v;}
        int cur=cost();
        for(long it=0;it<iters;it++){
            if(cur<best){best=cur;memcpy(bestA,A,sizeof(int)*n);
                int B[32];memcpy(B,bestA,sizeof(int)*n);
                for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(B[j]<B[i]){int t=B[i];B[i]=B[j];B[j]=t;}
                printf("restart %d it %ld cost %d set",restart,it,best);
                for(int i=0;i<n;i++)printf(" %d",B[i]);printf("\n");fflush(stdout);
                if(best==0)return 0;}
            double T=0.7*(1.0-(double)it/iters)+0.005;
            int idx=rnd()%(n-1); int old=A[idx];
            int v;
            if(rnd()%3==0){v=old+(int)(rnd()%21)-10; if(v<2||v>=K)continue;}
            else v=2+rnd()%(K-1);
            if(issq[v])continue;
            int dup=0;for(int i=0;i<n;i++)if(A[i]==v)dup=1;
            if(dup)continue;
            A[idx]=v; int c=cost();
            if(c<=cur|| (rnd()%1000000)/1e6 < exp(-(c-cur)/T)) cur=c;
            else A[idx]=old;
        }
    }
    printf("BEST cost %d\n",best); return 0;
}
