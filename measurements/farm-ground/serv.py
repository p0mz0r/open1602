# Farm ground per phase group with paired errors, and how many of the industrialist's houses each service reaches.
import farms,glob,re,statistics as st,collections
S=[20,1,2,3,4,7,17,18,19,21]; P=range(0,1200,150); G={}
def met(a,s,p):
    f=f'{a}/runs/s{s}-m1200-p{p}-i1'
    seat=next(int(m[1]) for l in open(f+'.chars') if (m:=re.match(r'\D*(\d+).*industrialist',l)))
    cur=None; r=collections.Counter(); n=0; big=0
    for l in open(f+'.met',errors='ignore'):
        if m:=re.match(r'city of player (\d+).*?: (\d+) houses',l): cur=int(m[1]); n+=int(m[2]) if cur==seat else 0
        elif cur==seat and (m:=re.match(r'  reach (\d+) (\S+) .*: (\d+) built, (\d+) of (\d+) houses',l)): r[m[2]]+=int(m[4])
    return n,r
for a in('base','new'):
    for s in S:
        for p in P: G[a,s,p]=farms.one(f'{a}/runs/s{s}-m1200-p{p}-i1'),met(a,s,p)
def pr(x): return '%+.1f se %.1f'%(st.mean(x),st.stdev(x)/len(x)**.5)
for k in('spoilt','house','public'):
    F={p:[100*G['new',s,p][0][0][k]/G['new',s,p][0][0]['farms']-100*G['base',s,p][0][0][k]/G['base',s,p][0][0]['farms'] for s in S if G['new',s,p][0][0]['farms'] and G['base',s,p][0][0]['farms']] for p in P}
    print(k,'per 100 farms',*(100*sum(G[a,s,p][0][0][k] for s in S for p in P)/sum(G[a,s,p][0][0]['farms'] for s in S for p in P) for a in('base','new')),'diff',pr(sum(F.values(),[])),'by phase',{p:round(st.mean(x),1) for p,x in F.items()})
U=[st.mean(G['new',s,p][0][2])-st.mean(G['base',s,p][0][2]) for s in S for p in P if G['new',s,p][0][2] and G['base',s,p][0][2]]; print('farm use diff',pr(U))
for k in('farms','houses'): print(k,*(sum(G[a,s,p][0][0][k] for s in S for p in P) for a in('base','new')),'diff',pr([G['new',s,p][0][0][k]-G['base',s,p][0][0][k] for s in S for p in P]))
for k in('chapel','church','tavern','fire_station','doctor','school','college','bathhouse','theatre'):
    sh=lambda a,s,p:100*G[a,s,p][1][1][k]/G[a,s,p][1][0]
    ok=[(s,p) for s in S for p in P if G['base',s,p][1][0] and G['new',s,p][1][0]]
    print(k,'%% of houses reached %.0f %.0f'%tuple(st.mean(sh(a,*q) for q in ok) for a in('base','new')),'diff',pr([sh('new',*q)-sh('base',*q) for q in ok]))
