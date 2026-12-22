"""Build a new release with python3 package.py v1 after updating the skill heading."""
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
from hashlib import sha256
import re,sys,json
s=Path('review-ml-paper')
d=Path('downloads')
v=sys.argv[1]
assert re.fullmatch('v[0-9]+(?:[.][0-9]+)*',v)
assert '# ML Paper Review · '+v+'\n' in (s/'SKILL.md').read_text()
paths=[s/'SKILL.md',s/'agents/openai.yaml']+[s/'references'/(name+'.md') for name in ['audit','comparisons','continuity','editing','reader','review-cases','reviewer','structure','supervision','visuals']]
paths += [s/'references/offline-review.md',s/'scripts/render_review.py']
paths += [s/'assets'/name for name in ('review.html','review.css','state.js','review.js')]
for f in paths:
 assert not f.is_symlink()
 for ref in re.findall(r'\]\((references/[^)#]+)',f.read_text()):assert s/ref in paths
dst=d/'releases'/('review-ml-paper-'+v+'.zip')
import io
buf=io.BytesIO()
with ZipFile(buf,'w') as z:
 for f in paths:
  info=ZipInfo(f.as_posix());info.external_attr=0o100644<<16
  z.writestr(info,f.read_bytes(),compress_type=ZIP_DEFLATED)
b=buf.getvalue()
if dst.exists():assert dst.read_bytes()==b,'Use a new version for changed content.'
else:dst.write_bytes(b)
assert ZipFile(dst).testzip()==None
(d/'review-ml-paper.zip').write_bytes(b)
(d/'latest.json').write_text(json.dumps(dict(version=v,download='releases/'+dst.name,sha256=sha256(b).hexdigest(),bytes=len(b)),indent=2)+'\n')
