"""Puts one site's files on this branch; Cloudflare fetches them within 15 minutes.
Usage: python3 publish.py kvallsgatan|namnmusik FOLDER   (then commit and push this branch)"""
import sys,json,hashlib,pathlib
name,src=sys.argv[1],pathlib.Path(sys.argv[2]);assert name in('kvallsgatan','namnmusik') and (src/'index.html').exists()
H=pathlib.Path(__file__).parent;M=H/'manifest.json';m=json.loads(M.read_text()) if M.exists() else {}
m={k:v for k,v in m.items() if not k.startswith(name+'/')};(H/'blobs').mkdir(exist_ok=True)
for f in sorted(src.rglob('*')):
    if f.is_file():
        b=f.read_bytes();n=hashlib.sha256(b).hexdigest()[:20]+f.suffix;(H/'blobs'/n).write_bytes(b);m[f'{name}/{f.relative_to(src).as_posix()}']=n
for f in (H/'blobs').iterdir():
    if f.name not in m.values():f.unlink()
M.write_text(json.dumps(m,indent=1));print(len(m),'files')
