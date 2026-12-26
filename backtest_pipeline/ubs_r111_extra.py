import pickle,collections,datetime as D,sys
P=pickle.load(open(sys.argv[1],'rb'))
def pf(v):
    g=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return g/l if l else float('inf')
SETS=['P19','P20','P21','P24','P35','X2']
def sat(a,b):
    d=a.date()
    while d<b.date():
        d+=D.timedelta(1)
        if d.weekday()==5: return True
    return False
print('set  n   netto  USD/op  PF | PF senza dom-sera(23h dom) | extra costo per op 0,12/0,25/0,49 USD (=1/4,1/2,1 spread su 10 barili) | weekend n')
for s in SETS:
    a=[x for b in 'abcd' for x in P[s+b]['pos']]
    pn=[x['pnl'] for x in a]; net=sum(pn)
    nodom=[x['pnl'] for x in a if not (x['ent'].hour==23 and x['ent'].weekday()==6)]
    ndom=len(a)-len(nodom)
    ex=[round(pf([p-c for p in pn]),2) for c in (0.1225,0.245,0.49)]
    wk=sum(1 for x in a if sat(x['ent'],x['ext']))
    print(s,len(a),round(net),round(net/len(a),2),round(pf(pn),2),'|',round(pf(nodom),2),'(dom-sera n=%d)'%ndom,'|',ex,'|',wk)
# k extra
print('\nblocco k (BCM-like) con extra costo:')
for s in SETS:
    pn=[x['pnl'] for x in P[s+'k']['pos']]
    print(s,len(pn),round(sum(pn),1),[round(pf([p-c for p in pn]),2) for c in (0.1225,0.245,0.49)])
