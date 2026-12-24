"""Build the public catalog from tracked face files. No network or tokens needed."""
import hashlib, json, re, struct
from pathlib import Path

def animated(data):
    if len(data)<4: return False
    count=data[2]
    if len(data)<4+20*count:return False
    return any(data[4+i*20+15]&127==23 and data[4+i*20+14]>1 for i in range(count))

files=[]
for p in sorted(Path('faces').iterdir()):
    if not p.is_file() or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,105}\.(bin|png)',p.name):
        continue
    data=p.read_bytes()
    if not data or len(data)>16_000_000:continue
    sha=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    entry={'name':p.name,'type':'file','sha':sha,'size':len(data)}
    if p.suffix=='.bin' and animated(data):entry['animated']=True
    files.append(entry)
if not any(f['name'].endswith('.bin') for f in files):raise SystemExit('Refusing empty catalog')
Path('catalog.json').write_text(json.dumps({'schema':'riro-studio-index-v1','files':files},separators=(',',':'))+'\n',encoding='utf-8')
