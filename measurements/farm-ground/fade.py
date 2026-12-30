import farms,glob,re,statistics as st
S=[20,1,2,3,4,7,17,18,19,21]
def g(a,M,ps):
    r=[farms.one(f'{a}/runs/s{s}-m{M}-p{p}-i1')[0] for s in S for p in ps]
    F=sum(c['farms'] for c in r); return f"farms {F} spoilt {100*sum(c['spoilt'] for c in r)/F:.1f}% house/100 {100*sum(c['house'] for c in r)/F:.0f} public/100 {100*sum(c['public'] for c in r)/F:.0f}"
for M,ps in((600,[0]),(1200,[0]),(1200,[150,300,450,600,750,900,1050]),(1200,range(0,1200,150))):
    for a in('base','new'): print(M,list(ps) if len(list(ps))<8 else 'all',a,g(a,M,ps))
for p in range(0,1200,150): print('phase',p,*(g(a,1200,[p]) for a in('base','new')),sep=' | ')
print('--- minute 600, all phases'); 
for a in('base','new'): print(a,'phases 150-1050',g(a,600,range(150,1200,150)),'| all',g(a,600,range(0,1200,150)))
def d(M,k,ps):
    x=[]
    for s in S:
        for p in ps:
            b,n=(farms.one(f'{a}/runs/s{s}-m{M}-p{p}-i1')[0] for a in('base','new'))
            if b['farms'] and n['farms']: x.append(100*n[k]/n['farms']-100*b[k]/b['farms'])
    return '%+.1f se %.1f'%(st.mean(x),st.stdev(x)/len(x)**.5)
for M in(600,1200):
    for k in('spoilt','house','public'): print(M,k,'phase 0',d(M,k,[0]),'| other phases',d(M,k,range(150,1200,150)),'| all',d(M,k,range(0,1200,150)))
def use(M):
    x=[]
    for s in S:
        for p in range(0,1200,150):
            b,n=(farms.one(f'{a}/runs/s{s}-m{M}-p{p}-i1')[2] for a in('base','new'))
            if b and n: x.append(st.mean(n)-st.mean(b))
    return '%+.1f se %.1f'%(st.mean(x),st.stdev(x)/len(x)**.5)
print('farm use',600,use(600),1200,use(1200))
