# Two builds seat by seat: python -I measurements/bench/pair.py BASE CANDIDATE (names in measurements/bench)
import csv,statistics as S,sys,collections
L=lambda n:{(r['seed'],r['phase'],r['player']):r for r in csv.DictReader(open(f'measurements/bench/{n}.csv')) if r['industrialists']=='1'}
A,B=L(sys.argv[1]),L(sys.argv[2]); assert A.keys()==B.keys()
# Characters are drawn during the game: with other rule values the same seat may play another one.
assert all(A[k]['character']==B[k]['character'] for k in A), 'the seats play other characters, compare per character unpaired'
def sh(ks,name):
    ks=list(ks); c=lambda D:sum(int(D[k]['collapse'])>0 for k in ks); f=lambda D,q:[float(D[k][q]) for k in ks]
    d=[b-a for a,b in zip(f(A,'residents'),f(B,'residents'))]
    fx=sum(int(A[k]['collapse'])>0 and int(B[k]['collapse'])==0 for k in ks); nw=sum(int(A[k]['collapse'])==0 and int(B[k]['collapse'])>0 for k in ks)
    print(f"{name:14} n{len(ks)} coll {c(A)}->{c(B)} (gone {fx} new {nw}) res {S.mean(f(A,'residents')):.0f}->{S.mean(f(B,'residents')):.0f} {S.mean(d):+.0f} se {S.stdev(d)/len(d)**.5:.0f} peak {S.mean(f(A,'peak')):.0f}->{S.mean(f(B,'peak')):.0f} gold med {S.median(f(A,'gold')):.0f}->{S.median(f(B,'gold')):.0f} debt {sum(x<0 for x in f(A,'gold'))}->{sum(x<0 for x in f(B,'gold'))} none {sum(x==0 for x in f(A,'residents'))}->{sum(x==0 for x in f(B,'residents'))}")
sh(A,'all')
for c in sorted({r['character'] for r in A.values()}): sh([k for k in A if A[k]['character']==c],c)
for s in sorted({k[0] for k in A if A[k]['character']=='industrialist'}, key=int):
    sh([k for k in A if k[0]==s and A[k]['character']=='industrialist'],'  ind '+s)
