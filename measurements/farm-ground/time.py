# When each house and public tile on farm ground came, relative to its farm: replays the seed at rising minutes. time.py ARM SEED M1,M2,..
import os,subprocess,sys,collections
sys.argv=[sys.argv[0]]+sys.argv[1:]
from concurrent.futures import ThreadPoolExecutor
import farms
a,s,Ms=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(",")]
E=dict(os.environ,ANNO1602_DIR=r"D:\GAMES\ANNO1602"); E["PATH"]=r"C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;"+E["PATH"]
t=f"C:/tmp/farmc/{a}/bin/o1602-tool.exe"; k=dict(env=E,creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS)
os.makedirs("C:/tmp/farmc/t",exist_ok=True)
def run(m):
    f=f"C:/tmp/farmc/t/{a}-s{s}-m{m}"
    if not os.path.exists(f+".inst"):
        subprocess.run([t,"bench","--players","5","--seed",s,"--minutes",str(m),"--period","30","--level","2","--ai","open1602","--ai-phase","0","--industrialists","1","--out",f+".o1602"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,**k)
        with open(f+".inst","w") as o: subprocess.run([t,"state",f+".o1602","--town-instances"],stdout=o,**k)
    return f
with ThreadPoolExecutor(8) as x: F=list(x.map(run,Ms))
seat=1
import re
seat=next(int(m[1]) for l in open(f"C:/tmp/farmc/{a}/runs/s{s}-m600-p0-i1.chars") if (m:=re.match(r'\D*(\d+).*industrialist',l)))
first={};circ={}
for n,f in zip(Ms,F):
    B=[]
    for l in open(f+".inst",errors="ignore"):
        if l.startswith("circle"): q,b=l[6:].split(":"); circ[int(q)]=list(map(int,b.split()))
        m=farms.rx.match(l)
        if m:
            v=tuple(map(int,m.groups()))
            if v[2]==seat: B.append(v); kind='house' if v[5]==13 else v[3]; first.setdefault((v[0],kind,v[6],v[7]),n)
houses=collections.defaultdict(int)
tile={(v[0],v[6]+i,v[7]+j):v for v in B for i in range(v[8]) for j in range(v[9])}
C=collections.Counter()
for v in B:
    if v[3] not in farms.FARM: continue
    r,cx,cy,px,py=v[10:15]; fb=first[(v[0],v[3],v[6],v[7])]; L=[]
    for y in range(cy-r,cy+py+r+1):
        for x in range(cx-r,cx+px+r+1):
            dx=max(0,cx-x,x-cx-px); dy=max(0,cy-y,y-cy-py)
            if dy>r or(r>1 and dx>circ[r][dy]): continue
            w=tile.get((v[0],x,y))
            if w is None or w is v: continue
            kind='house' if w[5]==13 else 'public' if 17<=w[5]<=27 else None
            if kind:
                b=first[(w[0],'house' if kind=='house' else w[3],w[6],w[7])]
                when='after' if b>fb else 'before' if b<fb else 'same'; C[kind,when]+=1; L.append((kind,b))
    if L: print(v[0],v[3],v[6:8],'farm',fb,sorted(collections.Counter(L).items()))
print(a,s,dict(C))
