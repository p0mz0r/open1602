# Classifies every house, public building and farm the trace saw. Only buildings still standing at the end count under "standing".
import re,glob,collections,farms
R=re.compile(r'FT (\d+) (\w+) id (\d+) island (\d+) city (\d+) at (\d+),(\d+) houses (\d+) over (\d+) town (\d+) clear (\d+) slot (\d+) level (\d+) tries (\d+) best (-?\d+) zone (\d) reserved (\d)')
A=collections.Counter(); S=collections.Counter(); total=0; expl=0; clear=collections.Counter(); T=collections.Counter()
for f in sorted(glob.glob('new/runs/*-m1200-*.met')):
    f=f[:-4]; ev=[]
    for l in open(f+'.err',errors='ignore'):
        if m:=R.match(l): ev.append((int(m[1]),m[2])+tuple(map(int,m.groups()[2:])))
    seat=next(int(m[1]) for l in open(f+'.chars') if (m:=re.match(r'\D*(\d+).*industrialist',l)))
    circ={};B=[]
    for l in open(f+'.inst'):
        if l.startswith('circle'): q,b=l[6:].split(':'); circ[int(q)]=list(map(int,b.split()))
        m=farms.rx.match(l)
        if m:
            v=tuple(map(int,m.groups()))
            if v[2]==seat: B.append(v)
    last={}
    for e in ev: last[e[3],e[5],e[6],e[1]]=e
    def why(e):
        if e is None: return 'untraced (swap, move, other path)'
        t,k,i,isl,c,x,y,h,over,town,cl,slot,lev,tr,best,z,res=e
        if over==0: return 'clear ground when built'
        if h<12: return 'before the plan (under 12 houses)'
        if k=='public': return 'public, reserved plot' if res else 'public, by score'
        if lev==1 and tr>=1 or lev>=2: return 'house, last search'
        return 'house, other'
    for e in ev:
        g=0 if e[0]<300 else 300 if e[0]<600 else 600 if e[0]<900 else 900
        if e[1]=='farm': A['farm',g]+=1; A['farm on town',g]+=e[9]>=6; A['farm town tiles',g]+=e[9]
        else:
            A[e[1],g]+=1; A[e[1]+' on farm',g]+=e[8]>0
            if e[8]: clear[e[1],why(e),'0' if e[10]==0 else '1-9' if e[10]<10 else '10+']+=1
    tile={(v[0],v[6]+i,v[7]+j):v for v in B for i in range(v[8]) for j in range(v[9])}
    for v in B:
        if v[3] not in farms.FARM: continue
        fe=last.get((v[0],v[6],v[7],'farm')); r,cx,cy,px,py=v[10:15]
        for y in range(cy-r,cy+py+r+1):
            for x in range(cx-r,cx+px+r+1):
                dx=max(0,cx-x,x-cx-px); dy=max(0,cy-y,y-cy-py)
                if dy>r or(r>1 and dx>circ[r][dy]): continue
                w=tile.get((v[0],x,y))
                if w is None or w is v: continue
                k='house' if w[5]==13 else 'public' if 17<=w[5]<=27 else None
                if not k: continue
                e=last.get((w[0],w[6],w[7],k)); total+=1
                if e and fe and fe[0]>e[0]: S[k,'farm built onto the town later']+=1
                elif e and not fe: S[k,'farm itself untraced (moved)' ]+=1
                else: S[k,why(e)]+=1
print('tiles at the end',total)
for k,n in S.most_common(): print(k,n)
print('placements'); 
for k in sorted(A,key=str): print(k,A[k])
print('clear lots left when built on farm ground')
for k in sorted(clear): print(k,clear[k])
