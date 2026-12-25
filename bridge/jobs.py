import json,shlex,subprocess,uuid
from datetime import datetime,timezone
from .security import DATA,WORKSPACE,safe_path
QUEUE=DATA/'jobs.json'
ALLOWED={'pwd','ls','find','python','python3','node','git'}
def _load():
 if not QUEUE.exists(): return {}
 try: return json.loads(QUEUE.read_text(encoding='utf-8'))
 except (OSError,json.JSONDecodeError): return {}
def _save(items):
 DATA.mkdir(exist_ok=True); tmp=QUEUE.with_suffix('.tmp'); tmp.write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf-8'); tmp.replace(QUEUE)
def all_jobs(): return list(_load().values())
def stage(kind,payload):
 items=_load(); jid=str(uuid.uuid4()); job={'id':jid,'kind':kind,'payload':payload,'status':'pending_approval','created_at':datetime.now(timezone.utc).isoformat(),'result':None}; items[jid]=job; _save(items); return job
def decide(jid,approve):
 items=_load(); job=items.get(jid)
 if not job: raise KeyError('المهمة غير موجودة')
 if job['status']!='pending_approval': raise ValueError('المهمة ليست معلقة')
 if not approve: job['status']='rejected'; items[jid]=job; _save(items); return job
 try:
  if job['kind']=='write_file':
   target=safe_path(job['payload']['path']); target.parent.mkdir(parents=True,exist_ok=True); target.write_text(job['payload']['content'],encoding='utf-8'); job['result']={'message':'تم حفظ الملف','path':str(target.relative_to(WORKSPACE))}; job['status']='completed'
  elif job['kind']=='command':
   raw=job['payload']['command']
   if any(x in raw for x in (';','&&','||','|','>','<',chr(96),'$(')): raise ValueError('تركيب shell المركب غير مسموح')
   argv=shlex.split(raw)
   if not argv or argv[0] not in ALLOWED: raise ValueError('الأمر غير مسموح')
   result=subprocess.run(argv,cwd=WORKSPACE,capture_output=True,text=True,timeout=45,check=False)
   job['result']={'return_code':result.returncode,'stdout':result.stdout[-8000:],'stderr':result.stderr[-8000:]}; job['status']='completed' if result.returncode==0 else 'failed'
  else: raise ValueError('نوع مهمة غير معروف')
 except Exception as exc: job['status']='failed'; job['result']={'error':str(exc)}
 items[jid]=job; _save(items); return job
