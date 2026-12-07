import os
FRAME=open('cornice.svg.txt').read()
import sys,json
F='/tmp/node_modules/@fontsource'
def page(d,pat=''):
    ff=''.join(f"@font-face{{font-family:{n};font-weight:{w};src:url({F}/{p}/files/{p}-latin-{w}-normal.woff2)}}" for n,p,w in [('Archivo','archivo',800),('Archivo','archivo',700),('Karla','karla',400),('Karla','karla',700),('Nanum','nanum-pen-script',400)])
    def f(it,en,v,cls=''):
        return f'<div class="f {cls}"><span class="l">{it} <i>{en}</i></span><span class="v">{v}</span></div>'
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{ff}
@page{{size:210mm 148mm;margin:0}}*{{box-sizing:border-box}}html,body{{margin:0;width:210mm;height:148mm}}
body{{display:grid;grid-template-columns:72mm 1fr;background:#fff8f0;color:#24277a;font:400 11pt Karla;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.p{{position:relative;background-color:#f27630;background-image:radial-gradient(circle,rgba(255,255,255,.9) 0 1.3mm,transparent 1.45mm),radial-gradient(circle,rgba(255,255,255,.7) 0 .85mm,transparent 1mm);background-size:15mm 15mm;background-position:0 0,7.5mm 8mm;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6mm}}
.p::after{{content:"";position:absolute;top:0;bottom:0;right:-3mm;width:6mm;background:radial-gradient(circle,#f27630 0 3mm,transparent 3.1mm) 0 0/6mm 7mm repeat-y}}
.p svg{{width:52mm;rotate:-5deg;filter:drop-shadow(0 3mm 3mm rgba(80,20,0,.25))}}
.logo{{position:absolute;top:7mm;right:9mm;width:24mm;height:24mm}}.r{{position:relative}}
.r{{padding:10mm 11mm 8mm 14mm;display:flex;flex-direction:column}}
.k{{font:700 8.5pt Karla;letter-spacing:.16em;text-transform:uppercase;color:#e04e1b}}
h1{{font:800 27pt/1 Archivo;margin:1.5mm 0 0}}h1 em{{font-style:normal;color:#e04e1b}}
.bow{{width:17mm;margin:1.5mm 0 3mm 34mm}}
.f{{display:flex;align-items:baseline;gap:3mm;border-bottom:.35mm dashed rgba(36,39,122,.45);padding:1.6mm 0 .6mm;min-height:9.5mm}}
.f .l{{font:700 9.5pt Karla;white-space:nowrap}}.f .l i{{font-weight:400;opacity:.65}}
.f .v{{font:400 19pt/1 Nanum;color:#e04e1b;flex:1}}
.msg{{min-height:17mm;align-items:flex-start}}.msg .v{{font-size:17pt;line-height:1.05}}
.ft{{margin-top:auto;font-size:8.5pt;line-height:1.45;opacity:.9}}.ft b{{color:#e04e1b}}
{pat}</style></head><body>
{FRAME}<div class="p"><svg viewBox="0 0 300 240" fill="none" stroke="#24277a" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M40 80 L260 60 L272 190 L52 210 Z" fill="#fff8f0"/><path d="M40 80 L160 150 L260 60"/><path d="M150 132 c-14 -18 -36 -10 -26 4 c6 8 20 4 26 -4 c8 -12 30 -18 30 -4 c0 12 -20 10 -30 4 M150 132 l-12 18 M150 132 l14 16" stroke="#e04e1b"/></svg></div>
<div class="r"><span class="k">Buono regalo · Gift voucher</span><h1>Regala l'<em>italiano</em></h1>
<svg class="bow" viewBox="0 0 80 26" fill="none" stroke="#24277a" stroke-width="2.4" stroke-linecap="round"><path d="M40 14 C28 2 8 4 12 14 C16 22 30 18 40 14 C50 10 70 4 68 14 C66 24 50 18 40 14 M40 14 l-12 10 M40 14 l12 10"/></svg>
{f('Per','For',d.get('per',''))}{f('Da','From',d.get('da',''))}{f('Ti regalo','A gift of',d.get('cosa',''))}{f('Messaggio','Message',d.get('msg',''),'msg')}{f('Valido fino al','Valid until',d.get('scad',''))}
<p class="ft">Per usarlo scrivimi a <b>italianoconirene@gmail.com</b> o prenota la prova gratuita su <b>italianoconirene.com</b><br><i>To use it, email me or book your free trial at italianoconirene.com</i></p></div>
</body></html>'''
from playwright.sync_api import sync_playwright
ex={'per':'Sarah','da':'Tom','cosa':'5 lezioni di italiano · 5 Italian lessons','msg':'Per il nostro viaggio in Sicilia! Buon divertimento ☺','scad':'31 dicembre 2027'}
P={
'1-pallini':'',
'2-righe':'.p{background-image:repeating-linear-gradient(90deg,#f27630 0 9mm,#fff8f0 9mm 18mm)!important;background-size:auto!important}.p::after{background:radial-gradient(circle,#f27630 0 3mm,transparent 3.1mm) 0 0/6mm 7mm repeat-y}',
'3-quadretti':'.p{background-color:#fff8f0!important;background-image:linear-gradient(90deg,rgba(242,118,48,.55) 50%,transparent 50%),linear-gradient(rgba(242,118,48,.55) 50%,transparent 50%)!important;background-size:12mm 12mm!important;background-position:0 0!important}.p::after{background:radial-gradient(circle,#f6a170 0 3mm,transparent 3.1mm) 0 0/6mm 7mm repeat-y}',
'4-posta-aerea':".p{background:repeating-linear-gradient(-45deg,#e04e1b 0 4mm,#fff8f0 4mm 8mm,#24277a 8mm 12mm,#fff8f0 12mm 16mm)!important}.p::before{content:'';position:absolute;inset:5mm;background:#f27630}.p::after{display:none}.p>*{position:relative;z-index:1}",
'4b':'body{position:relative;padding:5mm;grid-template-columns:67mm 1fr!important}.frame{position:absolute;inset:0;width:210mm;height:148mm;z-index:0}.p,.r{position:relative;z-index:1}.p{background-image:none!important}',
'5-stelline':'.p{background-image:url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 width=%2760%27 height=%2760%27%3E%3Cpath d=%27M15 8 l2 6 6 2 -6 2 -2 6 -2 -6 -6 -2 6 -2z%27 fill=%27%23fff8f0%27/%3E%3Cpath d=%27M45 38 l1.4 4 4 1.4 -4 1.4 -1.4 4 -1.4 -4 -4 -1.4 4 -1.4z%27 fill=%27%23fff8f0%27 opacity=%27.75%27/%3E%3C/svg%3E")!important;background-size:16mm 16mm!important;background-position:0 0!important}',
}
jobs={'buono-regalo-esempio':(ex,P['4b']),'buono-regalo-vuoto':({},P['4b'])}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for n,(d,pt) in jobs.items():
        open(f'{n}.html','w').write(page(d,pt)); pg=b.new_page()
        pg.goto(f'file://'+os.path.abspath(f'{n}.html')+''); pg.wait_for_timeout(500)
        pg.pdf(path=f'{n}.pdf',width='210mm',height='148mm',print_background=True)
        pg.set_viewport_size({'width':794,'height':560}); pg.screenshot(path=f'{n}.png')
    b.close()
