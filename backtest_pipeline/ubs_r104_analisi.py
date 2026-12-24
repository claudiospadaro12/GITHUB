import sys,runpy,io,contextlib,collections,statistics as S,datetime as D
sys.argv=['x',sys.argv[1]]
buf=io.StringIO()
with contextlib.redirect_stdout(buf): ns=runpy.run_path('backtest_pipeline/ubs_r104_parse.py')
res=ns['res']; pf=ns['pf']
for sp in ('A5','A10'):
    P=[p for b in 'ABC' for p in res[sp+b]['pos']]
    win=[p for p in P if p['v']>0]
    print(sp,'win rate',round(len(win)/len(P),3),'avg win',round(S.mean(p['v'] for p in win),1),'avg loss',round(S.mean(p['v'] for p in P if p['v']<=0),1))
    # entry at session open: minute 14:30/15:30 BCM  (09:30 NY)
    def isopen(p): 
        t=p['t']; return (t.hour,t.minute) in ((14,30),(15,30))
    op=[p for p in P if isopen(p)]; ot=[p for p in P if not isopen(p)]
    print(' entrate all apertura (09:30 NY)',len(op),pf([p['v'] for p in op]),' altre',len(ot),pf([p['v'] for p in ot]))
    # entries with overnight pending (entry hour <=15) vs intraday
    og=[p for p in P if p['t'].hour<16]; ig=[p for p in P if p['t'].hour>=16]
    print(' ingresso prima 16:00 BCM',len(og),pf([p['v'] for p in og]),' dopo',len(ig),pf([p['v'] for p in ig]))
    # durata
    dw=[(p['t2']-p['t']).total_seconds()/3600 for p in win]; dl=[(p['t2']-p['t']).total_seconds()/3600 for p in P if p['v']<=0]
    print(' dur h win med',round(S.median(dw),1),'loss med',round(S.median(dl),2),' loss<1h',sum(1 for x in dl if x<1),'/',len(dl))
    # net con peggior caso slippage apertura: assume 0.3% extra per trade entrato all'apertura? sim: sottrai 0.2% del prezzo * vol
    for sl in (0.001,0.002,0.003):
        v=[p['v']-sl*p['px']*p['vol']*(2) for p in P]  # ingresso+uscita
        print(' slippage extra',sl*100,'% a lato -> PF',pf(v))
    # nozionale
    print(' nozionale medio',round(S.mean(p['px']*p['vol'] for p in P)),'max',round(max(p['px']*p['vol'] for p in P)),' ritorno su 80k totale',round(sum(p['v'] for p in P)/800,2),'%')
    # 2018+ e anni
    # stop/tp distanza dal prezzo: dalla uscita
    tp=[p for p in win]; print(' vincite % mediana',round(S.median(abs(p['px2']-p['px'])/p['px']*100 for p in tp),2),' perdite % mediana',round(S.median(abs(p['px2']-p['px'])/p['px']*100 for p in P if p['v']<=0),2))
print('--- esempi entrate all apertura A5')
P=[p for b in 'ABC' for p in res['A5'+b]['pos']]
op=[p for p in P if (p['t'].hour,p['t'].minute) in ((14,30),(15,30))]
for p in op[:14]: print(p['t'],p['t2'],p['dir'],p['vol'],p['px'],p['px2'],round(p['v'],1))
print('perdenti all apertura',sum(1 for p in op if p['v']<=0),'/',len(op),' media win',round(S.mean(p['v'] for p in op if p['v']>0),1))
import collections
print('minuti di ingresso aperture',collections.Counter((p['t'].hour,p['t'].minute) for p in op))
print('chiusura stesso minuto',sum(1 for p in op if p['t2']==p['t']))
print('=== SENZA entrate al minuto di apertura (post hoc, informativo)')
for sp in ('A5','A10'):
    for b in 'ABC':
        ps=[p['v'] for p in res[sp+b]['pos'] if (p['t'].hour,p['t'].minute) not in ((14,30),(15,30))]
        print(sp,b,pf(ps),'top3-out',ns['top3'](ps))
    Q=[p for b in 'ABC' for p in res[sp+b]['pos'] if (p['t'].hour,p['t'].minute) not in ((14,30),(15,30))]
    yrs=collections.defaultdict(list)
    for p in Q: yrs[p['t2'].year].append(p['v'])
    print(sp,'TOT',pf([p['v'] for p in Q]),'top3-out',ns['top3']([p['v'] for p in Q]),'anni',{y:(pf(v)[0],len(v)) for y,v in sorted(yrs.items())})
    print(sp,'2018+',pf([p['v'] for p in Q if p['t2']>=D.datetime(2018,1,1)]))
    # quota netto delle aperture
    P=[p for b in 'ABC' for p in res[sp+b]['pos']]
    tot=sum(p['v'] for p in P); op=sum(p['v'] for p in P if (p['t'].hour,p['t'].minute) in ((14,30),(15,30)))
    print(sp,'quota netto aperture',round(op/tot*100,1),'%','; chiusura stesso minuto',sum(1 for p in P if p['t2']==p['t'] ),'/',len(P))
    # slippage extra su non-open
    for sl in (0.001,0.002):
        print(sp,'non-open slip',sl*100,'% lato',pf([p['v']-sl*p['px']*p['vol']*2 for p in Q]))
