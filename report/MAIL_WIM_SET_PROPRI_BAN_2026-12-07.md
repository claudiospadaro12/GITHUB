# Bozza mail a Wim (versione inglese completa, aggiornata 07/12/2026) - la invia Claudio

**Subject:** UBS on prop firms: what makes a set truly "our own"? (4 short questions)

Hi Wim,

thanks for your earlier reply (30/11), it was very helpful. I'd like to follow up with a few concrete questions, because I want to avoid any risk of being flagged as a copy of other users on a prop firm.

I understand nobody can guarantee anything and that the prop decides. I'm only asking for your practical experience and what you've seen working.

For transparency: I use the UBS engine with my own license (never modified or copied) and test sets in the tester and on demo. I create sets with my own magic number and comment, but I want to understand whether that is really enough. I don't resell or share your files.

1) If I optimize a set myself with the UBS Optimizer on my own data, then give it my own magic number and comment: in your experience, is that enough for the trades to be "unique"? Or do you also recommend changing the structure, for example the structure timeframe (H1/H2/H4), the number of bars used for highs/lows, the distances and filters, the trading hours, the symbol or the timeframe?

2) From what you have seen, what do users who were flagged have in common (same public set files, same entry/exit times as many others, same lot sizes), and what do users who have kept their accounts for many payouts do differently?

3) The portfolio randomization you are adding to the App: what exactly will it randomize (which sets are picked, parameter ranges, entry/exit timing), and roughly when will it be available? Is it meant to replace the entry randomization, which you said to avoid on scalp sets?

4) The UBS Optimizer App (the external program): what does it do that the built-in MT5 Strategy Tester optimization cannot? For example the scoring/ranking of sets, the plateau/robustness checks, the walk-forward, the portfolio building with limits on drawdown, or the creation of unique portfolios for prop firms? And when I optimize on MT5 alone, which of those steps am I missing?
A technical note: on my Windows 11 PC the installer is blocked by Smart App Control (installer.dll is not signed: "Bad Image"). Is there a signed build, or a known way around this, other than turning Smart App Control off?

For context: we measured that +-20% variations of the same set keep about 80-99% of the original entries (same direction, within one hour), so we don't consider this enough to make a set different, and we'd like to understand what you consider "different enough" in practice.

(Optional) 5) On the native Dow (U30USD) some sets give "Invalid stops" because the symbol's tick size is 0.1: does V9.8/9.99 normalize the levels? What do you recommend?

Any short answer, even one line per question, would be great. Thank you again for your time and for the work on UBS.

Best regards,
Claudio
