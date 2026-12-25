import hmac, secrets
from pathlib import Path
from fastapi import HTTPException
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'
WORKSPACE=ROOT/'workspace'
ENV_FILE=DATA/'.env'
def ensure_config():
 DATA.mkdir(exist_ok=True); WORKSPACE.mkdir(exist_ok=True); (DATA/'logs').mkdir(exist_ok=True)
 if not ENV_FILE.exists():
  ENV_FILE.write_text('MUNYAR_MCP_TOKEN='+secrets.token_urlsafe(40)+'\n'+'MUNYAR_ADMIN_TOKEN='+secrets.token_urlsafe(40)+'\n',encoding='utf-8'); ENV_FILE.chmod(0o600)
def load_config():
 ensure_config(); out={}
 for line in ENV_FILE.read_text(encoding='utf-8').splitlines():
  if '=' in line and not line.startswith('#'):
   k,v=line.split('=',1); out[k.strip()]=v.strip()
 return out
def check_secret(candidate,expected):
 if not candidate or not hmac.compare_digest(candidate,expected): raise HTTPException(401,'Unauthorized')
def safe_path(relative):
 rel=Path(relative)
 if rel.is_absolute() or '..' in rel.parts: raise ValueError('المسار غير مسموح')
 target=(WORKSPACE/rel).resolve(); base=WORKSPACE.resolve()
 if target!=base and base not in target.parents: raise ValueError('المسار خارج مساحة العمل')
 return target
