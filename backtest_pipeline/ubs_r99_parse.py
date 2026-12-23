# Parser R99: python3 -I backtest_pipeline/ubs_r99_parse.py <cartella_con_UBSR99_*/x/report/> ; elenca i deal di Em9, Em14, St9, St14 (tester) e li confronta con i deal reali di ABTG_DEALS (magic 982062 Emily, 992031 Stefy; orologio FTMO = BCM + 1 h).
import re,glob,sys
B=sys.argv[1]
RX=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
for j in ('Em9','Em14','St9','St14'):
    h=glob.glob(B+'UBSR99_%s_M4_80000_2026/x/report/*.htm'%j)[0]; t=open(h,'rb').read().decode('utf-16'); print('==',j)
    for m in RX.finditer(t): print(' ',m.group(1),m.group(2),m.group(3),m.group(4),m.group(5),'profit',m.group(8))
