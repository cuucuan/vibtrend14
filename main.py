import json as J,os
from statistics import median as M
I,O='/input','/output';S=('no_change','step_stable','sustained_rise','spike_recovery','insufficient_data');R=range
for f in[x for x in os.listdir(I)if x[-3:]=='.in']:
 T,V=J.load(open(I+'/'+f)).values();z=0;o=None;h=M(V)*.3;at,av=zip(*[x for x in zip(T,V)if x[1]>=h]);na=len(at)
 if na<15 or at[-1]-at[0]<14:z=4
 else:
  cs=na//36+1;Y=[M(av[i:i+cs])for i in R(0,na,cs)];bs=max(R(2,len(Y)-2),key=lambda i:M(Y[i:i+4])/M(Y[i-6:i]or Y[:i]));j=bs*(M(Y[bs:])>1.12*M(Y[:bs]));b=M(Y[:j or 12])
  pk=max(Y);pi=Y.index(pk);pb=M(Y[:pi]or Y[:2])
  if pi>=2 and pk>1.22*pb and(j==0 or pi<=j+2):j=pi;b=pb
  if j>0:
   pk2=max(Y[j:]);en=Y[-1];z=1
   if pk2>1.22*b and (en-b)/(pk2-b)<.45:z=3
   elif en>M(Y[j:j+4])*1.1:z=2
   pl=M(Y[j+2:]or Y[j:]);k=next((x for x in R((j-1)*cs,na)if av[x]>b+.4*(pl-b)),na-1)
   while k>0 and av[k-1]>b+.3*(pl-b):k-=1
   o=at[k]
   if z==2:
    ya=M(Y[j:j+3]);o=max(at[k]-14,at[j*cs]-(ya-b)/((en-ya)/(at[-1]-at[j*cs])or 1))
   if na-k<7:z=0
 J.dump({'label':S[z],'onset_time':o if z else None},open(O+'/'+f[:-3]+'.out','w'))
