import hmac
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from mcp.server.fastmcp import FastMCP
from .security import load_config,safe_path
from .jobs import stage
cfg=load_config()
mcp=FastMCP('Munyar AI Bridge',instructions='Read workspace files. Stage mutations only; human approval is required in the local dashboard.',host='127.0.0.1',port=8766)
@mcp.tool()
def workspace_list(path:str='.') -> dict:
 '''List entries inside the private workspace.'''
 folder=safe_path(path)
 if not folder.exists() or not folder.is_dir(): return {'error':'المجلد غير موجود'}
 return {'path':path,'entries':[{'name':p.name,'type':'directory' if p.is_dir() else 'file'} for p in sorted(folder.iterdir())[:200]]}
@mcp.tool()
def workspace_read(path:str) -> dict:
 '''Read a UTF-8 text file from workspace only.'''
 p=safe_path(path)
 if not p.is_file(): return {'error':'الملف غير موجود'}
 if p.stat().st_size>256000: return {'error':'الملف يتجاوز 256KB'}
 try: return {'path':path,'content':p.read_text(encoding='utf-8')}
 except UnicodeDecodeError: return {'error':'الملف ليس UTF-8'}
@mcp.tool()
def stage_file_write(path:str,content:str) -> dict:
 '''Stage a file write. Human approval is required in the dashboard.'''
 safe_path(path)
 if len(content.encode())>128000: return {'error':'المحتوى يتجاوز 128KB'}
 j=stage('write_file',{'path':path,'content':content}); return {'status':j['status'],'job_id':j['id'],'message':'بانتظار موافقتك في لوحة التحكم'}
@mcp.tool()
def stage_command(command:str) -> dict:
 '''Stage an allowlisted command; nothing runs before dashboard approval.'''
 if len(command)>500: return {'error':'الأمر طويل جداً'}
 j=stage('command',{'command':command}); return {'status':j['status'],'job_id':j['id'],'message':'بانتظار الموافقة اليدوية'}
class BearerAuth(BaseHTTPMiddleware):
 async def dispatch(self,request,call_next):
  token=request.headers.get('authorization',''); expected='Bearer '+cfg['MUNYAR_MCP_TOKEN']
  if not hmac.compare_digest(token,expected): return JSONResponse({'error':'Unauthorized'},status_code=401)
  return await call_next(request)
if __name__=='__main__':
 import uvicorn
 app=mcp.streamable_http_app(); app.add_middleware(BearerAuth); uvicorn.run(app,host='127.0.0.1',port=8766)
