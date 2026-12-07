import re,glob,sys
def rd(p):
    b=open(p,'rb').read(); return b.decode('utf-16') if b[:2] in (b'\xff\xfe',b'\xfe\xff') else b.decode('utf-8','ignore')
def num(s):
    s=s.replace('\xa0','').replace(' ','').replace(',','.') if s.count(',')==1 and s.count('.')==0 else s.replace('\xa0','').replace(' ','').replace(',','')
    try: return float(s)
    except: return None
def deals(p):
    t=rd(p); i=t.find('Commissioni'); 
    # tabella deal: righe con data 'YYYY.MM.DD'
    rows=re.findall(r'<tr[^>]*>(.*?)</tr>',t[i-3000:],re.S); out=[]
    for r in rows:
        c=[re.sub(r'<[^>]+>','',x).strip() for x in re.findall(r'<td[^>]*>(.*?)</td>',r,re.S)]
        if len(c)>=12 and re.match(r'\d{4}\.\d\d\.\d\d',c[0]): out.append(c)
    return out
if __name__=='__main__':
    p=glob.glob(sys.argv[1]+'/*/report/*.htm')[0]; D=deals(p); print(len(D)); print(D[:3]); print(D[-2:])
