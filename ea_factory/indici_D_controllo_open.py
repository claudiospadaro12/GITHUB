import sys; sys.path.insert(0,'/home/user/GITHUB/ea_factory')
exec(open('/home/user/GITHUB/ea_factory/indici_D_controllo_m1.py').read().split("res_d1=[]")[0])   # costruisce 'day' (barre cash FTMO)
import indici_famiglie as X
y=pd.read_csv('/tmp/claude-0/d1/D1_Dow30.csv',sep=';',parse_dates=['date']).set_index('date').sort_index()
yy=y[y.index.year>=2020].copy()
for variante in ('yahoo','hybrid_open_ftmo','hybrid_ohlc_ftmo'):
    z=yy.copy()
    if variante!='yahoo':
        j=z.join(day[['O','H','L','C']],how='inner')
        z=z.loc[j.index].copy()
        if variante=='hybrid_open_ftmo': z['open']=j.O
        else: z['open'],z['high'],z['low'],z['close']=j.O,j.H,j.L,j.C
    z=z.reset_index().rename(columns={'index':'date'}); z['date']=z['date'].dt.strftime('%Y-%m-%d'); z.to_csv('/tmp/claude-0/hyb_tmp.csv',sep=';',index=False)
    orig=pd.read_csv
    def rc(path,*a,**k):
        if 'Dow30' in str(path): path='/tmp/claude-0/hyb_tmp.csv'
        return orig(path,*a,**k)
    pd.read_csv=rc
    m=X.carica('Dow30'); pd.read_csv=orig
    e,_=X.entries_D(m,dict(X.DEF['D'])); df=X.fin(X.run(m,e,1.0,1)); df=df[df.t_in.dt.year>=2020]
    print(variante,len(df),round(F.pf(df.R.values),2),'lordo',round(F.pf(df.Rl.values),2))
