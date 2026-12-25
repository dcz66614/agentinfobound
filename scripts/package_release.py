import zipfile,os,hashlib
files=[]
for root,dirs,fs in os.walk('.'):
    dirs[:]=[d for d in dirs if d not in ('__pycache__','release','.git')]
    for f in fs:
        p=os.path.join(root,f)
        if p.endswith(('.pyc','.aux','.log','.out','.bbl','.blg')): continue
        files.append(p)
files=sorted(files)
os.makedirs('release',exist_ok=True)
out='release/P071-agentinfobound.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for p in files:
        zi=zipfile.ZipInfo(p[2:],date_time=(2026,12,24,0,0,0)); zi.external_attr=0o644<<16
        z.writestr(zi,open(p,'rb').read(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
print(out,os.path.getsize(out),hashlib.sha256(open(out,'rb').read()).hexdigest(),len(files))
