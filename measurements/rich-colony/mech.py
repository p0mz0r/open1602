# Seat 3 of a logged pair: colonies, refusals, wood, gold, residents: python -I mech.py LOG...
import re,sys,collections
for f in sys.argv[1:]:
    why=collections.Counter(); ev=[]; rows=[]; rates=0; gold={}
    for l in open(f,encoding='latin1'):
        m=re.match(r'\[ai 3 (\d+)s\] (.*)',l)
        if not m: continue
        t=int(m[1])//60; x=m[2]
        if x.startswith('DIAG want refuse'):
            why[re.match(r'DIAG want refuse (.*?) plan',x)[1]]+=1
        elif 'verdict refused: not positive' in x: rates+=1
        elif re.match(r'found a city|found from|colony ship \d+ loaded|DIAG end|no island|exploring for|turns back|.*for wood, woodcutter',x) or 'goes home to load' in x: ev.append(f'{t} {x[:95]}')
        elif x.startswith('track gold'): gold[t]=int(x.split()[2])
        elif x.startswith('track city'):
            g={int(a):b.split('/') for a,b in re.findall(r' (\d+):(\S+)',x.split('classes')[0])}
            p=re.match(r'track city (\S+) people (\d+)',x)
            c=re.findall(r' (\d+)/\d+/\d+',x.split('classes')[1])
            rows.append((t,p[1],int(p[2]),'/'.join(c),int(g.get(23,[0]*6)[4])//32,g.get(16,['']*6)[5],g.get(17,['']*6)[5]))
    print('==',f.split('/')[-1],'not-positive lines',rates,dict(why))
    last=None;n=0
    for e in ev:
        k=e.split(' ',1)[1]
        if k!=last: print('  ',e); n+=1
        last=k
        if n>45: break
    big={}
    for r in rows:
        if r[0]//50 not in big or r[0]//50==big[r[0]//50][0]//50 and r[0]==big[r[0]//50][0] and r[2]>big[r[0]//50][2]: big[r[0]//50]=r
    for r in big.values(): print('   min',r[0],'gold',gold.get(r[0]),'city',r[1],'people',r[2],'classes',r[3],'wood t',r[4],'tobacco/cocoa ratio',r[5],r[6])
    print('   last',max(rows),'gold',list(gold.items())[-1])
