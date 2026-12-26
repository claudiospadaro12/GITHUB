# R113: python3 -I backtest_pipeline/ubs_r113_parse.py <R113_estratta> <R112_estratta> <uscita_csv>
# Confronta le passate W (hard SL f x Exit_stop, f = A 0,5 / B 0,75 / C 1,0 / D 1,25) con F-d e F-k di R112 (stessi set, hard SL = 0).
import glob,re,sys,csv,datetime as D,collections
B13,B12,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
num=lambda x: float(x.replace(' ','').replace('\xa0','').replace('%','') or 0)
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>([A-Za-z0-9_.]+)</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>(\d+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>(-?[\d .]+)</td><td>([^<]*)</td>')
dt=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def pf(v):
    g=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return g/l if l else float('inf')
def leggi(B,pref,rx):
    J={}
    for f in sorted(glob.glob(B+'/'+pref+'_*/**/report/*.htm',recursive=True)):
        mm=re.search(rx,f)
        if not mm: continue
        job=mm.group(1)
        t=open(f,'rb').read().decode('utf-16','ignore'); s=re.sub(r'<[^>]+>','|',t); s=re.sub(r'[\s|]*\|[\s|]*','|',s)
        g=lambda k:(re.search(re.escape(k)+r'[^|]*\|([^|]*)\|',s) or [0,''])[1]
        opens=[];pos=[];brk=0;vir=0
        for m in row.finditer(t):
            ts,did,sy,ty,io,vol,px,od,cm,sw,pr,bal,cmt=m.groups(); v=num(cm)+num(sw)+num(pr)
            if io=='in': opens.append([dt(ts),ty,float(vol),v,float(px)])
            else:
                a=opens.pop(0) if opens else [dt(ts),'?',float(vol),0.0,0.0]
                pos.append(dict(ent=a[0],ext=dt(ts),side=a[1],pnl=a[3]+v,cmt=cmt.strip()))
                c=cmt.strip().lower()
                if c.startswith('[sl'): brk+=1
                elif c.startswith('sl'): vir+=1
        dd=g('Equità Drawdown Massima'); ddp=re.search(r'\(([\d.]+)%\)',dd)
        J[job]=dict(pf=num(g('Fattore di Profitto')),op=int(num(g('Numero di Operazioni di Trading Totali'))),net=num(g('Profitto Totale Netto')),
            ddp=float(ddp.group(1)) if ddp else -1,q=g('Qualità dello Storico'),pos=pos,brk=brk,vir=vir,
            maxloss=min([p['pnl'] for p in pos]) if pos else 0)
    return J
W=leggi(B13,'UBSR113',r'UBSR113_(W\d\d[A-D][dk])_')
F=leggi(B12,'UBSR112',r'UBSR112_(F\d\d[dk])_') if B12!='-' else {}
print('passate R113:',len(W),'| controlli R112:',len(F))
FR={'A':0.5,'B':0.75,'C':1.0,'D':1.25}
out=[]
neutro={}
print('\njob    f     op  (F)   PF  (F)     net (F)      DD%   maxloss (F)   uscite [sl broker / sl EA  (F: broker/EA)   neutro')
for s in ['19','24','35']:
    for c in 'ABCD':
        for b in 'dk':
            j='W'+s+c+b; r=W.get(j); ctl=F.get('F'+s+b)
            if not r: print(j,'MANCA'); continue
            ne=None
            if ctl:
                ne=abs(r['op']-ctl['op'])<=0.02*ctl['op'] and abs(r['pf']-ctl['pf'])<=0.05 and abs(r['net']-ctl['net'])<=0.05*abs(ctl['net'])
                mig=r['pf']>=ctl['pf']+0.10 and r['net']>=0.9*ctl['net']
            else: mig=None
            neutro[(s,c,b)]=(ne,mig)
            print(j,FR[c],r['op'],'(%s)'%(ctl['op'] if ctl else '-'),r['pf'],'(%s)'%(ctl['pf'] if ctl else '-'),r['net'],'(%s)'%(ctl['net'] if ctl else '-'),r['ddp'],round(r['maxloss'],2),'(%s)'%(round(ctl['maxloss'],2) if ctl else '-'),'|',r['brk'],r['vir'],'(%s/%s)'%((ctl['brk'],ctl['vir']) if ctl else ('-','-')),'|',ne)
            out.append(dict(job=j,f=FR[c],op=r['op'],pf=r['pf'],net=r['net'],dd=r['ddp'],q=r['q'],maxloss=round(r['maxloss'],2),brk=r['brk'],vir=r['vir'],
                f_op=ctl['op'] if ctl else '',f_pf=ctl['pf'] if ctl else '',f_net=ctl['net'] if ctl else '',f_maxloss=round(ctl['maxloss'],2) if ctl else '',neutro=ne,migliorativo=mig))
print('\n=== G3: valore piu stretto neutro in entrambi i blocchi, per set ===')
for s in ['19','24','35']:
    ok=[c for c in 'ABCD' if neutro.get((s,c,'d'),(None,))[0] and neutro.get((s,c,'k'),(None,))[0]]
    print('P'+s,'neutri in d e k:',ok,'-> piu stretto:',(FR[ok[0]] if ok else 'nessuno'))
    mg=[c for c in 'ABCD' if neutro.get((s,c,'d'),(None,None))[1] and neutro.get((s,c,'k'),(None,None))[1]]
    print('   migliorativi in entrambi (G4):',mg)
keys=sorted({k for o in out for k in o})
with open(OUT,'w',newline='') as fo:
    w=csv.DictWriter(fo,fieldnames=keys,delimiter=';'); w.writeheader(); w.writerows(out)
