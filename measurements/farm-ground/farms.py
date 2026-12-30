# Blocked ground of every pasture, plantation and grain farm of the industrialist, base against new. farms.py MINUTES
import re,glob,sys,collections,statistics as st
rx=re.compile(r'building island (\d+) city (\d+) owner (\d+) role \d+ id (\d+) kind (\d+) prod (\d+) at (\d+),(\d+) size (\d+)x(\d+) radius (\d+) serves \S+ centre (-?\d+),(-?\d+) parity (\d+),(\d+)')
FARM={21501,21503,21505,21507,21509,21511,21513,21515,21517}
def one(f):
    seat=next(int(m[1]) for l in open(f+'.chars') if (m:=re.match(r'\D*(\d+).*industrialist',l)))
    circ={};B=[]
    for l in open(f+'.inst',errors='ignore'):
        if l.startswith('circle'): a,b=l[6:].split(':'); circ[int(a)]=list(map(int,b.split()))
        m=rx.match(l)
        if m:
            v=tuple(map(int,m.groups()))
            if v[2]==seat: B.append(v)
    tile={(v[0],v[6]+i,v[7]+j):v for v in B for i in range(v[8]) for j in range(v[9])}
    c=collections.Counter()
    for v in B:
        if v[3] not in FARM: continue
        r,cx,cy,px,py=v[10:15]; n=b=0
        for y in range(cy-r,cy+py+r+1):
            for x in range(cx-r,cx+px+r+1):
                dx=max(0,cx-x,x-cx-px); dy=max(0,cy-y,y-cy-py)
                if dy>r or(r>1 and dx>circ[r][dy]): continue
                t=tile.get((v[0],x,y))
                if t is v: continue
                n+=1
                if t is None or t[5] in(9,10) or t[4]in(10,11): continue
                k='road' if t[4]==1 else 'house' if t[5]==13 else 'public' if 17<=t[5]<=27 else 'market' if t[5] in(7,8) else 'work' if t[4]==14 else 'nature'
                c[k]+=1; b+=k in('house','public')
        c['farms']+=1; c['land']+=n; c['spoilt']+=b>=6
    out=open(f+'.out',errors='ignore').read()
    R=[tuple(map(int,z)) for z in re.findall(rf"player {seat}: (\d+) cities, (\d+) inhabitants, (-?\d+) gold",out)]
    c['houses']=sum(v[5]==13 for v in B)
    use=collections.defaultdict(list)
    cur=None
    for l in open(f+'.met',errors='ignore'):
        if m:=re.match(r'city of player (\d+)',l): cur=int(m[1])
        elif cur==seat and (m:=re.match(r'  use (\d+) \S+: (\d+) built, (\d+)% mean',l)) and int(m[1]) in FARM: use['u']+=[int(m[3])]*int(m[2])
    return c,R,use['u']
if __name__=='__main__':
  M=sys.argv[1]; T={'base':collections.Counter(),'new':collections.Counter()}; U={'base':[],'new':[]}; D=[]
  for f in sorted(glob.glob(f'new/runs/*-m{M}-*.met')):
    f=f[:-4]; r={}
    for a in T:
        r[a]=one(f.replace('new/',a+'/',1)); T[a]+=r[a][0]; U[a]+=r[a][2]
    D.append((r['base'][1][-1],r['new'][1][-1],r['base'][1],r['new'][1]))
    print(f[9:],*(f"{a}: res {r[a][1][-1][1]} gold {r[a][1][-1][2]} farms {r[a][0]['farms']} house {r[a][0]['house']} public {r[a][0]['public']} spoilt {r[a][0]['spoilt']} |" for a in T))
  for a in T: print(a,dict(T[a]),'farm use %.1f'%st.mean(U[a]))
  for i in range(0,len(D[0][2])):
    d=[y[i][1]-x[i][1] for _,_,x,y in D if len(x)>i and len(y)>i]
    if (i+1)%4==0: print('minute',30*(i+1),'residents base %.0f diff %+.0f se %.0f'%(st.mean(x[i][1] for _,_,x,_ in D),st.mean(d),st.stdev(d)/len(d)**.5))
