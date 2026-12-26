import glob,re,sys,datetime as D,collections,statistics as S
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>([A-Za-z0-9_.]+)</td><td>(buy|sell)</td><td>(in|out)</td>')
dt=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def ents(f):
    t=open(f,'rb').read().decode('utf-16','ignore'); return [(dt(m.group(1)),m.group(4)) for m in row.finditer(t) if m.group(5)=='in']
B=sys.argv[1].rstrip('/')+'/'  # cartella con r91x, r88x, r111 estratte
pairs={'P19':('r91x/UBSR91_P19M_*','r111/UBSR111_P19k_*'),'P20':('r91x/UBSR91_P20M_*','r111/UBSR111_P20k_*'),'P21':('r91x/UBSR91_P21M_*','r111/UBSR111_P21k_*'),'P24':('r91x/UBSR91_P24M_*','r111/UBSR111_P24k_*'),'P35':('r91x/UBSR91_P35M_*','r111/UBSR111_P35k_*'),'X2':('r88x/UBSR88_X2M_*','r111/UBSR111_X2k_*')}
for k,(a,b) in pairs.items():
    fa=glob.glob(B+a+'/**/report/*.htm',recursive=True); fb=glob.glob(B+b+'/**/report/*.htm',recursive=True)
    A=ents(fa[0]); Bd=ents(fb[0])
    lo=max(A[0][0],Bd[0][0]); A=[x for x in A if x[0]>=lo]; Bd=[x for x in Bd if x[0]>=lo]
    def match(X,Y,tol):
        n=0
        for t,s in X:
            if any(s==s2 and abs((t-t2).total_seconds())<=tol for t2,s2 in Y): n+=1
        return n
    m5=match(A,Bd,300); m60=match(A,Bd,3600)
    ha=S.mean(t.hour+t.minute/60 for t,_ in A); hb=S.mean(t.hour+t.minute/60 for t,_ in Bd)
    print(k,'BCM',len(A),'Duka',len(Bd),'comuni<=5min',m5,'(%d%% BCM)'%round(100*m5/len(A)),'<=1h',m60,'(%d%%)'%round(100*m60/len(A)),'ora media ingresso BCM %.2f Duka %.2f'%(ha,hb))
    # offset da +1h
    m_p1=sum(1 for t,s in A if any(s==s2 and abs((t-t2-D.timedelta(hours=1)).total_seconds())<=300 for t2,s2 in Bd))
    m_m1=sum(1 for t,s in A if any(s==s2 and abs((t-t2+D.timedelta(hours=1)).total_seconds())<=300 for t2,s2 in Bd))
    print('   se Duka sfasato di +1h/-1h: coincidenze 5min',m_p1,m_m1)
print('\n--- istogramma ora ingresso (server) P19 / P21 / P24 ---')
for k in ['P19','P21','P24']:
    a,b=pairs[k]
    A=ents(glob.glob(B+a+'/**/report/*.htm',recursive=True)[0]); Bd=ents(glob.glob(B+b+'/**/report/*.htm',recursive=True)[0])
    lo=max(A[0][0],Bd[0][0]); A=[x for x in A if x[0]>=lo]; Bd=[x for x in Bd if x[0]>=lo]
    print(k,'primo BCM',A[0][0],'primo Duka',Bd[0][0],'ultimo BCM',A[-1][0],'ultimo Duka',Bd[-1][0])
    ca=collections.Counter(t.hour for t,_ in A); cb=collections.Counter(t.hour for t,_ in Bd)
    print(' h  BCM Duka'); 
    for h in range(24): print('%2d %4d %4d'%(h,ca[h],cb[h]))
    # per anno
    ya=collections.Counter(t.year for t,_ in A); yb=collections.Counter(t.year for t,_ in Bd); print(' anni',dict(ya),dict(yb))
    # media per anno
    for y in (2024,2025,2026):
        xa=[t.hour+t.minute/60 for t,_ in A if t.year==y]; xb=[t.hour+t.minute/60 for t,_ in Bd if t.year==y]
        if xa and xb: print(' ',y,'media BCM %.2f Duka %.2f'%(S.mean(xa),S.mean(xb)))
