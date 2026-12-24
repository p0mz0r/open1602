import re,sys,collections
f=sys.argv[1]; seat=sys.argv[2]
def rd(p):
    b=open(p,'rb').read(); return b.decode('utf-16') if b[:2]==b'\xff\xfe' else b.decode('utf-8-sig','replace')
o=rd(f+'.out').replace('\r','')
cur=None
for l in o.split('\n'):
    m=re.match(r' +(\d+) +[\d.]+ ',l)
    if m: cur=int(m[1])
    m=re.search(r'player %s: (\d+) cities, (\d+) inhabitants, (-?\d+) gold, (\d+) units'%seat,l)
    if m and cur in (480,600,660,690,720,750,780,810,900,1020,1200): print(cur,m.groups())
c=collections.OrderedDict()
for l in rd(f+'.err').split('\n'):
    m=re.match(r'\[ai (\d) (\d+)s\] (.*)',l)
    if not m: continue
    t=int(m[2])//60; s=m[3]
    if s.startswith('disbands a soldier'):
        k=(m[1],s.split('(')[0]); c.setdefault(k,[0,t,s,0,'']); c[k][0]+=1; c[k][3]=t; c[k][4]=s
    if 'gives up city' in s: print('GIVEUP',m[1],t,s[:140])
    if m[1]==seat and s.startswith('goal') and t>480: print(t,s,end='; ')
print()
for k,v in c.items(): print(k,v)
