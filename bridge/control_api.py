from fastapi import FastAPI,Header,HTTPException
from fastapi.responses import FileResponse
from .security import ROOT,WORKSPACE,load_config,check_secret
from .jobs import all_jobs,decide
cfg=load_config(); app=FastAPI(title='Munyar AI Bridge Control',version='0.1.0')
@app.get('/')
def home(): return FileResponse(ROOT/'dashboard'/'index.html')
@app.get('/logo.svg')
def logo(): return FileResponse(ROOT/'dashboard'/'logo.svg',media_type='image/svg+xml')
@app.get('/api/status')
def status(): return {'name':'Munyar AI Bridge','status':'online','workspace':str(WORKSPACE)}
@app.get('/api/jobs')
def jobs(x_munyar_admin:str|None=Header(default=None)):
 check_secret(x_munyar_admin,cfg['MUNYAR_ADMIN_TOKEN']); return {'jobs':all_jobs()}
@app.post('/api/jobs/{job_id}/{action}')
def job_action(job_id:str,action:str,x_munyar_admin:str|None=Header(default=None)):
 check_secret(x_munyar_admin,cfg['MUNYAR_ADMIN_TOKEN'])
 if action not in ('approve','reject'): raise HTTPException(400,'Invalid action')
 try: return decide(job_id,action=='approve')
 except KeyError: raise HTTPException(404,'Job not found')
 except ValueError as exc: raise HTTPException(409,str(exc))
