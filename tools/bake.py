import asyncio,json,struct
from playwright.async_api import async_playwright
from gar import JS
import array
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=await b.new_page(viewport={'width':300,'height':500});pg.on('pageerror',lambda e:print('E',e))
    async def r(route):
      u=route.request.url
      if 'three.min' in u: await route.fulfill(body=JS,content_type='text/javascript')
      elif 'pessoas.bin' in u: await route.fulfill(status=404)
      elif u.startswith('http://localhost'): await route.continue_()
      else: await route.abort()
    await pg.route('**/*',r);await pg.add_init_script('window.__cap={}');await pg.goto('http://localhost:8123/index.html');await pg.wait_for_function("document.getElementById('load').textContent.startsWith('Troque')",timeout=60000)
    C=await pg.evaluate("__cap");await b.close()
  H={};D=b''
  for k,c in C.items():
    P=c['p'];v=len(P)//3;lo=[min(P[i::3]) for i in range(3)];hi=[max(P[i::3]) for i in range(3)];s=[(hi[i]-lo[i])/65535 or 1 for i in range(3)]
    q=array.array('H',[round((x-lo[i%3])/s[i%3]) for i,x in enumerate(P)]);w=int(v>65535);ix=array.array('I' if w else 'H',c['i']);h=dict(v=v,n=len(ix),w=w,lo=lo,s=s)
    for n,d in(('p',q.tobytes()),('i',ix.tobytes()),('m',bytes(c['m']))):
      D+=b'\0'*(-len(D)%4);h[n]=len(D);D+=d
    H[k]=h;print(k,v,len(ix)//3)
  j=json.dumps(H).encode();j+=b' '*(-(len(j)+4)%4);open('/home/claude/g/assets/pessoas.bin','wb').write(struct.pack('<I',len(j))+j+D);print(len(D)+len(j))
asyncio.run(main())
