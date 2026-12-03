from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
import base64
from zipfile import ZipFile, ZIP_DEFLATED

root=Path(__file__).resolve().parent
out=root/'store-assets'
out.mkdir(exist_ok=True)
im=Image.open('C:/Users/16704/AppData/Local/Temp/codex-clipboard-2c29ef3c-8151-443a-b63c-5899a5182288.png').convert('RGB')
d=ImageDraw.Draw(im)
# Keep the real active tab and navigation; clear private tabs and bookmarks.
d.rectangle((2040,0,2300,73),fill=im.getpixel((1800,35)))
d.rectangle((0,158,im.width-1,224),fill=im.getpixel((1800,190)))
d.rectangle((1915,83,2485,153),fill=im.getpixel((1800,190)))
for y in range(245,331): d.line((2450,y,im.width-1,y),fill=im.getpixel((2100,y)))
d.rectangle((995,1180,1610,1235),fill=im.getpixel((900,1200)))
d.rectangle((800,842,1760,975),fill=im.getpixel((700,900)))
# Remove the localized customize button without changing the page layout.
for y in range(1420,im.height): d.line((2450,y,im.width-1,y),fill=im.getpixel((2400,y)))
canvas=im.resize((1280,800),Image.Resampling.LANCZOS)
canvas.save(out/'screenshot-1-browser.png')
def embed(p): return 'data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()
logo=embed(root/'logo/logo128.png')
native=embed(out/'screenshot-1-browser.png')
css='''*{box-sizing:border-box}body{margin:0;color:#53371E;font-family:Arial,sans-serif}h1{font-family:Georgia,serif;font-weight:normal}.intro{width:1280px;height:800px;padding:60px;background:#E8E9E4}.intro>img{float:right;width:112px}.eyebrow{font-size:12px;letter-spacing:3px}h1{font-size:58px;margin:22px 0}.sub{font-size:23px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:38px}.tile{height:180px;padding:28px;border-radius:20px;display:flex;flex-direction:column;justify-content:end}.tile b{font-size:26px}.tile span{margin-top:12px;font-size:16px}.foot{font-size:16px;margin-top:30px}.small{width:440px;height:280px;display:flex;align-items:center;justify-content:center;text-align:center;background:#E8E9E4}.small img{width:90px;height:90px}.small h1{font-size:34px;margin:12px 0}.small p{font-size:14px;margin:0 0 20px}.wide{width:1400px;height:560px;background:#E8E9E4;display:flex;align-items:center;gap:48px;padding:45px 50px}.copy{width:350px;flex-shrink:0}.copy img{width:105px}.copy h1{font-size:58px;line-height:1.05;margin:16px 0 24px}.copy p{font-size:19px;line-height:1.5}.screen{width:840px;max-height:470px;object-fit:contain;border-radius:0;box-shadow:none}'''
colors=[('Oak Brown','#8C5A24','Window frame'),('Soft Cream','#F6EAD3','Toolbar & active tab'),('Pale Cream','#FBF3E3','New Tab background'),('Honey Gold','#D9A558','Autumn accents')]
tiles=''.join(f'<div class="tile" style="background:{c};color:{'#FFFFFF' if c=='#8C5A24' else '#53371E'}"><b>{n}</b><span>{c} · {role}</span></div>' for n,c,role in colors)
intro=f'<div class="intro"><img src="{logo}"><div class="eyebrow">A SOFT MOMENT FOR YOUR BROWSER</div><h1>Honey Bear Theme</h1><div class="sub">A little autumn comfort in every tab.</div><div class="grid">{tiles}</div><p class="foot">Native Chrome interface · Autumn bear artwork · No permissions required</p></div>'
small=f'<div class="small"><div><img src="{logo}"><h1>Honey Bear</h1><p>A little autumn comfort in every tab.</p><div class="eyebrow">CHROME THEME</div></div></div>'
wide=f'<div class="wide"><div class="copy"><img src="{logo}"><h1>Honey<br>Bear</h1><p>Warm honey. Soft cream.<br>Your little autumn companion.</p><div class="eyebrow">CHROME THEME</div></div><img class="screen" src="{native}"></div>'
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=str(Path.home()/'AppData/Local/ms-playwright/chromium-1248/chrome-win64/chrome.exe'))
    page=browser.new_page(device_scale_factor=1)
    for name,w,h,body in [('screenshot-2-introduction',1280,800,intro),('promo-440x280',440,280,small),('promo-1400x560',1400,560,wide)]:
        page.set_viewport_size({'width':w,'height':h})
        page.set_content('<meta charset="utf-8"><style>'+css+'</style>'+body)
        page.evaluate('document.fonts.ready')
        page.screenshot(path=str(out/(name+'.png')))
        assert Image.open(out/(name+'.png')).size==(w,h)
    browser.close()
for upload in (False,True):
    target=root.parent.parent/('honey-bear-theme-1.0.0'+('-upload' if upload else '')+'.zip')
    with ZipFile(target,'w',ZIP_DEFLATED) as z:
        for f in root.rglob('*'):
            if f.is_file() and (not upload or f.name=='manifest.json' or 'logo' in f.relative_to(root).parts or 'images' in f.relative_to(root).parts):
                z.write(f,f.relative_to(root).as_posix())
    with ZipFile(target) as z: assert z.testzip() is None
print('Created 2 screenshots, 2 promo images and validated ZIP packages.')

