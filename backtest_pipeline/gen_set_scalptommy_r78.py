#!/usr/bin/env python3
"""R78: set di prova -> report/UBS_R78_SET.zip: solo ScalpTommy_MEDIO_F.set (= MEDIO v2 BCM consegnato, venerdi 20:30 + hard SL 3395, identico a R63); le leve Exit_BE_start vanno nel campo imp dei job."""
import os, zipfile
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
b = open('forward_demo/SCALPTOMMY_SET_V2/ScalpTommy_MEDIO.set', 'rb').read(); assert b[:2] == b'\xff\xfe'
with zipfile.ZipFile('report/UBS_R78_SET.zip', 'w', zipfile.ZIP_DEFLATED) as z: z.writestr('ScalpTommy_MEDIO_F.set', b)
print('ok', len(b))
