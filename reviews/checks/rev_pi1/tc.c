/* REV_PI1 own Todd-Coxeter (HLT), all generators are involutions (table symmetric).
   Written with Claude (an AI model).  Input: ngens nrels maxcos ; then per relator: len g1 .. glen (0-based)
   Output: number of live cosets (order of the group, trivial subgroup); optional dump of the compacted table. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int ng, nr, *tab, *par, *rl, **rw; static long maxcos, ncos=0, nlive=0, ndef=0;
static int *queue; static long qh=0, qt=0, qcap;
static int find(int c){ while(par[c]!=c){ par[c]=par[par[c]]; c=par[c]; } return c; }
static void merge(int a,int b){ a=find(a); b=find(b); if(a==b) return; if(a>b){int t=a;a=b;b=t;} par[b]=a; nlive--;
  if(qt>=qcap){ qcap*=2; queue=realloc(queue,qcap*sizeof(int)); } queue[qt++]=b; }
static void coincidence(int a,int b){ merge(a,b);
  while(qh<qt){ int e=queue[qh++];
    for(int g=0;g<ng;g++){ int f=tab[(long)e*ng+g]; if(f<0) continue;
      tab[(long)e*ng+g]=-1; if(tab[(long)f*ng+g]==e) tab[(long)f*ng+g]=-1;
      int e1=find(e), f1=find(f);
      if(tab[(long)e1*ng+g]>=0) merge(f1,tab[(long)e1*ng+g]);
      else if(tab[(long)f1*ng+g]>=0) merge(e1,tab[(long)f1*ng+g]);
      else { tab[(long)e1*ng+g]=f1; tab[(long)f1*ng+g]=e1; } } }
  qh=qt=0; }
static int newcos(void){ if(ncos>=maxcos){ fprintf(stderr,"OVERFLOW at %ld cosets (live %ld)\n",ncos,nlive); printf("OVERFLOW live=%ld\n",nlive); exit(2);} 
  int c=ncos++; par[c]=c; for(int g=0;g<ng;g++) tab[(long)c*ng+g]=-1; nlive++; ndef++; return c; }
static void scanfill(int c,int *w,int L){
  for(;;){ c=find(c); int f=c,i=0; while(i<L && tab[(long)f*ng+w[i]]>=0){ f=tab[(long)f*ng+w[i]]; i++; }
    if(i==L){ if(f!=c) coincidence(f,c); return; }
    int b=c,j=L-1; while(j>=i && tab[(long)b*ng+w[j]]>=0){ b=tab[(long)b*ng+w[j]]; j--; }
    if(j<i){ coincidence(f,b); return; }
    if(j==i){ tab[(long)f*ng+w[i]]=b; tab[(long)b*ng+w[i]]=f; return; }
    int d=newcos(); tab[(long)f*ng+w[i]]=d; tab[(long)d*ng+w[i]]=f; } }
int main(int argc,char**argv){ if(scanf("%d %d %ld",&ng,&nr,&maxcos)!=3) return 1;
  rl=malloc(nr*sizeof(int)); rw=malloc(nr*sizeof(int*));
  for(int r=0;r<nr;r++){ scanf("%d",&rl[r]); rw[r]=malloc((rl[r]+1)*sizeof(int)); for(int i=0;i<rl[r];i++) scanf("%d",&rw[r][i]); }
  tab=malloc((size_t)maxcos*ng*sizeof(int)); par=malloc((size_t)maxcos*sizeof(int)); qcap=1<<20; queue=malloc(qcap*sizeof(int));
  if(!tab||!par){ fprintf(stderr,"malloc failed\n"); return 3; }
  newcos();
  for(long c=0;c<ncos;c++){ if(par[c]!=c) continue;
    for(int r=0;r<nr && par[c]==c;r++) scanfill((int)c,rw[r],rl[r]);
    if(par[c]!=c) continue;
    for(int g=0;g<ng;g++) if(tab[c*ng+g]<0){ int d=newcos(); tab[c*ng+g]=d; tab[(long)d*ng+g]=(int)c; }
    if((c&0xfffff)==0 && c) fprintf(stderr,"at %ld of %ld, live %ld\n",c,ncos,nlive); }
  printf("ORDER %ld (cosets defined in total %ld, table rows used %ld)\n",nlive,ndef,ncos);
  if(argc>1){ /* dump compacted table, renumbered in order of first appearance */
    int *nn=malloc(ncos*sizeof(int)); long k=0; for(long c=0;c<ncos;c++) nn[c]=(par[c]==c)?(int)k++:-1;
    FILE*fo=fopen(argv[1],"w"); fprintf(fo,"%ld %d\n",k,ng);
    for(long c=0;c<ncos;c++) if(par[c]==c){ for(int g=0;g<ng;g++) fprintf(fo,"%d ",nn[tab[c*ng+g]]); fprintf(fo,"\n"); }
    fclose(fo); }
  return 0; }
