# Cella "ribasso" del Dow per episodio (>= 10% su chiusure Dukascopy): python3 -I dow_ribasso_tabella.py <ep29/> <ep63/> <ep95/> <ep114/>
import glob,sys,datetime as D,collections
sys.argv_save=sys.argv[:]
import importlib.util
spec=importlib.util.spec_from_file_location('dq','/home/user/GITHUB/backtest_pipeline/dow_ribasso_analisi.py')
src=open('/home/user/GITHUB/backtest_pipeline/dow_ribasso_analisi.py').read().split("e29,e63,e95=")[0]
ns={}; exec(src,ns)
trades,EP,win,pf=ns['trades'],ns['EP'],ns['win'],ns['pf']
e29,e63,e95,e114=sys.argv[1:5]
def one(b,p): return glob.glob(b+p+'/*/report/*.htm')[0]
S={'DowCla':trades(one(e29,'UBSR29_MEDIOF60_M1_*')),
   'ScalpTommy':trades(one(e63,'UBSR63_MEDIOFW1_*'))+trades(one(e63,'UBSR63_MEDIOFW2_*')),
   'DowMax':trades(one(e95,'UBSR95_MEDIOFW1_*'))+trades(one(e95,'UBSR95_MEDIOFW2_*'))}
Q={'DowCla':'DCQ4','ScalpTommy':'STQ4','DowMax':'DMQ4'}
for k,tr in S.items():
    ep=[t for t in tr if any(win(e)[0]<=t[0]<win(e)[1] for e in EP)]
    h=trades(one(e114,'UBSR114_%s_*'%Q[k]))
    q4=[t for t in h if D.datetime(2018,10,3)<=t[0]<D.datetime(2019,1,3)]
    lungo=[t for t in tr if win(EP[4])[0]<=t[0]<win(EP[4])[1]]
    f=lambda s:(pf([x[2] for x in s]),len(s))
    print(k,'episodi 2020-26 PF %.2f n %d | Q4 2018 PF %.2f n %d | insieme PF %.2f n %d | ribasso lungo 2022 PF %.2f n %d'%(f(ep)+f(q4)+f(ep+q4)+f(lungo)))
