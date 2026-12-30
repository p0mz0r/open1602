import re,glob,statistics as st,random
def rd(f):
    seat=next(int(m[1]) for l in open(f+'.chars') if (m:=re.match(r'\D*(\d+).*industrialist',l)))
    R=[tuple(map(int,z)) for z in re.findall(r"player (\d+): \d+ cities, (\d+) inhabitants, (-?\d+) gold",open(f+'.out').read())]
    out={}
    for s in {r[0] for r in R}:
        x=[r for r in R if r[0]==s]; out[s==seat,s]=(x[-1][1],x[-1][2],x[-1][1]<.7*max(r[1] for r in x))
    return seat,out
D=[]
for f in sorted(glob.glob('new/runs/*-m1200-*.met')):
    n=rd(f[:-4]); b=rd(f[:-4].replace('new/','base/',1)); D.append((f[9:-10],b,n))
P=[(k,b[1][True,b[0]],n[1][True,n[0]]) for k,b,n in D]
d=[n[0]-b[0] for _,b,n in P]
print('n',len(P),'collapse',sum(b[2] for _,b,_ in P),'->',sum(n[2] for *_,n in P),'residents %.0f -> %.0f diff %+.0f se %.0f'%(st.mean(b[0] for _,b,_ in P),st.mean(n[0] for *_,n in P),st.mean(d),st.stdev(d)/len(d)**.5),'median gold',st.median(b[1] for _,b,_ in P),st.median(n[1] for *_,n in P),'debt',sum(b[1]<0 for _,b,_ in P),sum(n[1]<0 for *_,n in P))
print('new',[(k,b[0],n[0]) for k,b,n in P if n[2] and not b[2]]); print('gone',[(k,b[0],n[0]) for k,b,n in P if b[2] and not n[2]])
O=[(b[1][k][0],n[1][k][0]) for _,b,n in D for k in b[1] if not k[0] and k in n[1]]
e=[y-x for x,y in O]; print('others',len(O),'%.0f diff %+.0f se %.0f'%(st.mean(x for x,_ in O),st.mean(e),st.stdev(e)/len(e)**.5))
import farms
q={'house':[], 'public':[], 'spoilt':[], 'use':[]}
for f in sorted(glob.glob('new/runs/*-m1200-*.met')):
    f=f[:-4]; b=farms.one(f.replace('new/','base/',1)); n=farms.one(f)
    if b[0]['farms'] and n[0]['farms']:
        for k in ('house','public','spoilt'): q[k].append(100*n[0][k]/n[0]['farms']-100*b[0][k]/b[0]['farms'])
        q['use'].append(st.mean(n[2])-st.mean(b[2]))
for k,v in q.items(): print(k,'per 100 farms / points',len(v),'%+.1f se %.1f'%(st.mean(v),st.stdev(v)/len(v)**.5))
