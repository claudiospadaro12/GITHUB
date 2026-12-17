#!/usr/bin/env python3
"""Porta in inglese le ETICHETTE di un report HTML del Tester MT5 in italiano
(UTF-16). Numeri, date, tipi (buy/sell, in/out) sono gia' in formato inglese.
Uso: python3 -I mt5_report_to_english.py <input.htm> <output.htm>
Lavora su una COPIA: l'originale non si tocca."""
import re, sys
M = {
 'Report Strategy Tester':'Strategy Tester Report','Impostazioni':'Settings','Risultati':'Results',
 'Ordini':'Orders','Affari':'Deals',
 'Expert:':'Expert:','Simbolo:':'Symbol:','Periodo:':'Period:','Dati in ingresso:':'Inputs:',
 'Società:':'Company:','Valuta:':'Currency:','Deposito Iniziale:':'Initial Deposit:','Leva:':'Leverage:',
 'Qualità dello Storico:':'History Quality:','Barre:':'Bars:','Ticks:':'Ticks:','Simboli:':'Symbols:',
 'Profitto Totale Netto:':'Total Net Profit:','Bilancio Drawdown Assoluto:':'Balance Drawdown Absolute:',
 'Equità Drawdown Assoluta:':'Equity Drawdown Absolute:','Profitto Lordo:':'Gross Profit:',
 'Bilancio Drawdown Massimo:':'Balance Drawdown Maximal:','Equità Drawdown Massima:':'Equity Drawdown Maximal:',
 'Perdita Lorda:':'Gross Loss:','Bilancio Drawdown Relativo:':'Balance Drawdown Relative:',
 'Equità Drawdown Relativa:':'Equity Drawdown Relative:','Fattore di Profitto:':'Profit Factor:',
 'Payoff Atteso:':'Expected Payoff:','Livello di Margine:':'Margin Level:','Fattore di Recupero:':'Recovery Factor:',
 'Indice di Sharpe:':'Sharpe Ratio:','Z-Score:':'Z-Score:','AHPR:':'AHPR:','LR Correlazione:':'LR Correlation:',
 "Risultato dell' OnTester:":'OnTester result:','GHPR:':'GHPR:','LR Errore Standard:':'LR Standard Error:',
 'Numero di Operazioni di Trading Totali:':'Total Trades:','Operazioni di Trading Short (vincenti %):':'Short Trades (won %):',
 'Operazioni di Trading Long (vincenti %):':'Long Trades (won %):','Affari Totali:':'Total Deals:',
 'Operazioni di Trading in Profitto (% del totale):':'Profit Trades (% of total):',
 'Operazioni di Trading in Perdita (% del totale):':'Loss Trades (% of total):',
 'La più ampia operazione di trading in profitto:':'Largest profit trade:',
 'La più ampia operazione di trading in perdita:':'Largest loss trade:',
 'Media operazione di trading in profitto:':'Average profit trade:','Media operazione di trading in perdita:':'Average loss trade:',
 'Massima vincite consecutive ($):':'Maximum consecutive wins ($):','Massima perdite consecutive ($):':'Maximum consecutive losses ($):',
 'Massimale profitti consecutivi (il numero di):':'Maximal consecutive profit (count):',
 'Massimale perdite consecutive (il numero di):':'Maximal consecutive loss (count):',
 'Media vincite consecutive:':'Average consecutive wins:','Media perdite consecutive:':'Average consecutive losses:',
 'Correlazione (Profitti,MFE):':'Correlation (Profits,MFE):','Correlazione (Profitti,MAE):':'Correlation (Profits,MAE):',
 'Correlazione (MFE,MAE):':'Correlation (MFE,MAE):',
 'Tempo minimo di tenuta della posizione:':'Minimal position holding time:',
 'Tempo massimo di tenuta della posizione:':'Maximal position holding time:',
 'Tempo medio di tenuta della posizione:':'Average position holding time:',
 'Orario di Apertura':'Open Time','Ordine':'Order','Simbolo':'Symbol','Tipo':'Type','Volume ':'Volume','Prezzo':'Price',
 'Ora':'Time','Stato':'State','Commento':'Comment','Affare':'Deal','Direzione':'Direction','Commissioni':'Commission',
 'Swap ':'Swap','Profitto':'Profit','Bilancio':'Balance',
}
src, dst = sys.argv[1], sys.argv[2]
t = open(src, 'rb').read().decode('utf-16')
n = 0
def rep(m):
    global n
    k = m.group(2)
    if k in M:
        n += 1
        return m.group(1) + M[k] + m.group(3)
    return m.group(0)
t = re.sub(r'(<b>)([^<>]+)(</b>)', rep, t)          # titoli e intestazioni di tabella
t = re.sub(r'(<td[^>]*>)([^<>]+:)(</td>)', rep, t)   # etichette con ':' delle celle
t = t.replace('<title>Report Strategy Tester</title>', '<title>Strategy Tester Report</title>')
open(dst, 'wb').write(t.encode('utf-16'))
left = sorted(set(re.findall(r'<td[^>]*>([^<>]*[A-Za-zàèéìòù][^<>]*:)</td>', t)) - set(M.values()))
print('sostituzioni:', n); print('etichette con : non tradotte:', left)
