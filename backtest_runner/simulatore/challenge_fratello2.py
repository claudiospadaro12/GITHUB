"""Miscele per il fratello v2: tutti i sottoinsiemi (2-4) delle 10 gambe libere, PROP o MEDIO. Uso: challenge_fratello2.py <out_csv> <profilo> <size>"""
import sys,re
src=open('/tmp/claude-0/ddrun/challenge_3nuovi.py').read()
cut=src.index("OUTCSV=sys.argv[1]")
exec(compile(src[:cut],'c3n','exec'))
import pickle,itertools
SER.update(pickle.load(open('/tmp/claude-0/r37_altri4_series.pkl','rb')))
OUTCSV=sys.argv[1]; PR=sys.argv[2]; SZ=int(sys.argv[3])
LEG=['GoldenMax','GoldenCla','GoldenTommy','GoldenLory','GoldenNiky','ClauOro','ArtuGolden','ZoeGoldie','GoldHarbor','MaxGold']
SCEN[:]=[SCEN[0]]
KK=1.0; B0=80000.0; START=77600.0
for c in itertools.combinations(LEG,SZ):
    names=[n+':'+PR for n in c]
    go('+'.join(c)+' '+PR,names,(0,0,0,0))
