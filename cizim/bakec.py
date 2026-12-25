from all import R,REV
import io,os,sys
from PIL import Image
from playwright.sync_api import sync_playwright as P
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','art3','');os.makedirs(O,exist_ok=True)
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':1020,'height':960})
    for e in sys.argv[1:] or sorted({k[:-2] for k in R}):
        im=[];f=e+(f'_{REV[e]}' if e in REV else '')
        for n in(1,2):
            g.set_content('<body style="margin:0">'+R[f'{e}-{n}'].replace('width="960" height="900"','width="1020" height="960" style="display:block"'));im.append(Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA'))
        b=[i.getbbox() for i in im];U=(min(b[0][0],b[1][0]),min(b[0][1],b[1][1]),max(b[0][2],b[1][2]),max(b[0][3],b[1][3]))
        for n,i in enumerate(im,1):
            c=i.crop(U);c.thumbnail((640,640),Image.LANCZOS);c.save(f'{O}{f}-{n}.webp',quality=86,method=6)
        c=im[1].crop(b[1]);c.thumbnail((240,240),Image.LANCZOS);c.save(f'{O}{f}-s.webp',quality=86,method=6)
