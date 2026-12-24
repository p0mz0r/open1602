import re,sys
D={"base":r"C:\tmp\industrialist-final-3\pairs","guard":r"C:\tmp\lone-home\pairs3","wood":r"C:\tmp\lone-home-wood\pairs"}
for n in ("s17-p0-c5","s17-p0-c3","s17-p300-c5","s17-p300-c3","s18-p0-c5","s18-p0-c3"):
    for b,d in D.items():
        ev=[];rec=0;first={}
        gold={}
        for l in open(f"{d}\\{n}.err",encoding="latin1"):
            m=re.match(r"\[ai (\d+) (\d+)s\] (.*)",l)
            if not m: continue
            p,t,x=int(m[1]),int(m[2])//60,m[3]
            if p==3:
                if x.startswith("recruits"): rec+=1; first.setdefault("recruit",t)
                k=re.match(r"decision build id \S+ cand (20311|20517|20527|20305) city (\S+)",x)
                if k: first.setdefault({"20311":"castle","20517":"smith","20527":"foundry","20305":"tower"}[k[1]],t)
                k=re.match(r"city \S+: reserve \d+ gold for building 20305",x)
                if k: first.setdefault("tower",t)
                k=re.match(r"report: gold (-?\d+), .*",x)
                if k: gold[t]=int(k[1])
        rows={};t=None
        for l in open(f"{d}\\{n}.out",encoding="latin1"):
            m=re.match(r"\s+(\d+)\s+[\d.]+\s",l)
            if m:t=int(m[1])
            m=re.match(r"\s+player 3: (\d+) cities, (\d+) inhabitants, (-?\d+) gold, (\d+) units, (\d+) castles",l)
            if m and t: rows[t]=tuple(map(int,m.groups()))
        z=[t for t,r in sorted(rows.items()) if t>60 and r[1]==0]
        print(n,b,"first",first,"recruits",rec,"zero",z[:1])
        print("   c/inh/gold/units@",{t:rows[t] for t in (250,300,350,400,500,600) if t in rows})
