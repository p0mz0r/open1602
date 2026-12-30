# Farm circles from the first town plan on, against ad3b1b03. q.py MINUTES SEEDS PHASES THREADS
import os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
M=sys.argv[1]; S=sys.argv[2].split(","); P=sys.argv[3].split(","); T=int(sys.argv[4])
E=dict(os.environ,ANNO1602_DIR=r"D:\GAMES\ANNO1602"); E.pop("O1602_AI_LOG",None)
E["PATH"]=r"C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;"+E["PATH"]
def one(j):
    a,s,p=j; r="C:/tmp/farmc/"+a; f=f"{r}/runs/s{s}-m{M}-p{p}-i1"; t=r+"/bin/o1602-tool.exe"; k=dict(env=E,creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS)
    if os.path.exists(f+".met"): return j,0
    with open(f+".out","w") as o,open(f+".err","w") as e:
        c=subprocess.run([t,"bench","--players","5","--seed",s,"--minutes",M,"--period","30","--level","2","--ai","open1602","--ai-phase",p,"--per-player","--industrialists","1","--out",f+".o1602"],stdout=o,stderr=e,**k).returncode
    for x,n in ((["aggressor",f+".o1602"],".chars"),(["state",f+".o1602","--town-instances"],".inst"),(["state",f+".o1602","--city-metrics"],".met")):
        with open(f+n,"w") as o: subprocess.run([t,*x],stdout=o,stderr=subprocess.STDOUT,**k)
    return j,c
with ThreadPoolExecutor(T) as x:
    for j,c in x.map(one,[(a,s,p) for s in S for p in P for a in ("base","new")]):
        print(j,c,flush=True)
