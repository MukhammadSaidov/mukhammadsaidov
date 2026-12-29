# Run: python3 make.py   (put your photo next to this file as photo.jpg to show it in the hero)
import os, base64, math
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('assets', exist_ok=True)
BG,CARD,EDGE,TXT,MUT,LIME='#0e0f0e','#141614','#2a2e29','#f4f5ef','#8d948a','#d4ff3f'
JS,TS,HT,CS='#f1e05a','#3f87d6','#e85a34','#9b62d0'
SANS="-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
BIG="Impact,'Anton','Arial Narrow',sans-serif"
MONO="ui-monospace,'SF Mono',Consolas,Menlo,monospace"
def t(x,y,s,size=14,fill=TXT,f=SANS,extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-family="{f}" {extra}>{s}</text>'
def save(n,w,h,body,label):
    open('assets/'+n,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{body}</svg>')
def panel(w,h): return f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="14" fill="{BG}" stroke="{EDGE}"/>'
def head(n,title,cmd):
    return (t(32,44,f'({n})',14,LIME,MONO)+t(80,45,title,22,TXT,BIG,'letter-spacing="1.5"')
            +t(868,44,cmd,13,MUT,MONO,'text-anchor="end"')+f'<path d="M32 62H868" stroke="{EDGE}"/>')

# hero
b=panel(900,420)
b+=t(32,38,'@MUKHAMMADSAIDOV',12,TXT,MONO,'letter-spacing="2"')+t(868,38,'BASED IN SAMARKAND, UZBEKISTAN',12,TXT,MONO,'text-anchor="end" letter-spacing="2"')
b+=f'<path d="M32 54H868" stroke="{EDGE}"/>'
b+=f'<rect x="32" y="92" width="11" height="11" fill="{LIME}"/>'+t(52,103,"HI, I'M",15,TXT,MONO,'letter-spacing="4" font-weight="700"')
b+=t(32,180,'MUKHAMMAD',70,TXT,BIG,'textLength="400" lengthAdjust="spacingAndGlyphs"')
b+=t(32,256,'SAIDOV',70,TXT,BIG,'textLength="250" lengthAdjust="spacingAndGlyphs"')+f'<rect x="292" y="243" width="13" height="13" fill="{LIME}"/>'
for y,s,w in [(318,'CREATIVE',245),(372,'DEVELOPER',285)]:
    b+=t(32,y,s,52,'none',BIG,f'stroke="{TXT}" stroke-width="1.3" textLength="{w}" lengthAdjust="spacingAndGlyphs"')
b+=t(32,402,'+ Forex &amp; Futures trader · SNR educator',13,MUT,MONO)
if os.path.exists('photo.jpg'):
    d=base64.b64encode(open('photo.jpg','rb').read()).decode()
    b+=('<defs><clipPath id="c"><rect x="540" y="76" width="328" height="322" rx="10"/></clipPath>'
        '<filter id="g"><feColorMatrix type="saturate" values="0"/></filter></defs>'
        f'<image href="data:image/jpeg;base64,{d}" x="540" y="76" width="328" height="322" preserveAspectRatio="xMidYMid slice" clip-path="url(#c)" filter="url(#g)"/>')
else:
    b+=f'<rect x="540" y="76" width="328" height="322" rx="10" fill="{CARD}" stroke="{EDGE}"/>'
    b+=t(704,285,'MS',150,'none',BIG,f'text-anchor="middle" stroke="{LIME}" stroke-width="1.5"')
save('hero.svg',900,420,b,'Mukhammad Saidov, creative developer based in Samarkand')

# ticker
seg='✦ HTML ✦ CSS ✦ JAVASCRIPT ✦ TYPESCRIPT ✦ SUPPORT &amp; RESISTANCE '
s=''.join(t(i*640,30,seg,19,'#10120c',BIG,'textLength="630" lengthAdjust="spacingAndGlyphs"') for i in range(3))
save('ticker.svg',900,44,f'<rect width="900" height="44" rx="8" fill="{LIME}"/><g>{s}<animateTransform attributeName="transform" type="translate" from="0 0" to="-640 0" dur="14s" repeatCount="indefinite"/></g>','Skills ticker')

# about
b=panel(900,230)+head('01','ABOUT','$ whoami')
for i,(k,v) in enumerate([('role','Developer, trader and trading educator'),('stack','JavaScript, TypeScript, HTML, CSS'),('teaching','Free Support &amp; Resistance lessons for beginners'),('brands','SaidovPro · SNR Academy')]):
    y=102+i*32
    b+=t(32,y,'▸',14,LIME,MONO)+t(54,y,k,14,MUT,MONO)+t(190,y,v,15,TXT)
save('about.svg',900,230,b,'About Mukhammad Saidov')

# section title
save('work.svg',900,80,panel(900,80)+t(32,49,'(02)',14,LIME,MONO)+t(80,50,'SELECTED WORK',22,TXT,BIG,'letter-spacing="1.5"')+t(868,49,'./projects.sh --all',13,MUT,MONO,'text-anchor="end"'),'Selected work')

# project cards
def donut(cx,cy,pct,col):
    c=2*math.pi*30
    return (f'<circle cx="{cx}" cy="{cy}" r="30" fill="none" stroke="{EDGE}" stroke-width="8"/>'
            f'<circle cx="{cx}" cy="{cy}" r="30" fill="none" stroke="{col}" stroke-width="8" stroke-dasharray="{c*pct/100:.1f} {c:.1f}" transform="rotate(-90 {cx} {cy})"/>'
            +t(cx,cy+5,f'{pct}%',13,TXT,MONO,'text-anchor="middle"'))
for n,(file,name,d,lang,col,pct) in enumerate([
    ('netflix','Netflix-clone','Netflix interface clone','JavaScript',JS,63),
    ('united','United-Elite-Group','Website for United Elite Group','TypeScript',TS,95),
    ('beauty','Beauty-Salon','Beauty salon website','TypeScript',TS,91),
    ('snr','SNR Academy','Free trading lessons on Telegram','t.me/saidovsnr',LIME,None)],1):
    b=panel(440,180)+f'<path d="M.5 40H439.5" stroke="{EDGE}"/><circle cx="22" cy="21" r="4" fill="{LIME}"/>'
    b+=t(36,25,f'project_{n:02}',12,MUT,MONO)+t(418,26,'↗',16,LIME,SANS,'text-anchor="end"')
    b+=t(22,82,name,26,TXT,BIG,'letter-spacing=".5"')+t(22,110,d,13,MUT)
    b+=f'<circle cx="27" cy="150" r="5" fill="{col}"/>'+t(40,154,lang,12,TXT,MONO)
    if pct: b+=donut(382,125,pct,col)
    else: b+=f'<path d="M340 150L356 132L368 141L386 112L398 122L416 98" fill="none" stroke="{LIME}" stroke-width="3"/><path d="M336 98H420M336 156H420" stroke="{MUT}" stroke-dasharray="4 4"/>'
    save(f'p-{file}.svg',440,180,b,name)

# language stack
b=panel(900,230)+head('03','LANGUAGE STACK','> stack.scan')
for i,(n,p,c) in enumerate([('JavaScript',57,JS),('TypeScript',19,TS),('HTML',12,HT),('CSS',11,CS)]):
    y=98+i*32
    b+=f'<circle cx="38" cy="{y-5}" r="5" fill="{c}"/>'+t(54,y,n,14,TXT)+t(220,y,f'{p}%',13,c,MONO,'text-anchor="end"')
    b+=f'<rect x="246" y="{y-10}" width="622" height="9" rx="4.5" fill="{EDGE}"/><rect x="246" y="{y-10}" width="{622*p/100:.0f}" height="9" rx="4.5" fill="{c}"></rect>'
save('stack.svg',900,230,b,'JavaScript 57%, TypeScript 19%, HTML 12%, CSS 11%')

# contact
b=panel(900,150)+t(32,44,'(04)',14,LIME,MONO)+t(32,100,"LET'S BUILD SOMETHING",40,TXT,BIG,'letter-spacing="1"')+t(32,128,'Portfolio and Telegram below',13,MUT,MONO)+f'<rect x="806" y="50" width="62" height="62" rx="31" fill="{LIME}"/>'+t(837,93,'↓',34,'#10120c',SANS,'text-anchor="middle"')
save('contact.svg',900,150,b,"Let's build something")

G='https://github.com/mukhammadsaidov'
def img(n,w='100%',alt=''): return f'<img src="./assets/{n}" width="{w}" alt="{alt}">'
def card(u,n,a): return f'  <a href="{u}">{img(n,"49%",a)}</a>\n'
md=''.join(f'<p align="center">{img(n,alt=a)}</p>\n\n' for n,a in [('hero.svg','Mukhammad Saidov, creative developer'),('ticker.svg','Skills'),('about.svg','About me'),('work.svg','Selected work')])
md+='<p align="center">\n'+card(G+'/Netflix-clone','p-netflix.svg','Netflix-clone')+card(G+'/United-Elite-Group','p-united.svg','United-Elite-Group')+card(G+'/Beauty-Salon','p-beauty.svg','Beauty-Salon')+card('https://t.me/saidovsnr','p-snr.svg','SNR Academy')+'</p>\n\n'
md+=f'<p align="center">{img("stack.svg",alt="Language stack")}</p>\n\n<p align="center">{img("contact.svg",alt="Contact")}</p>\n\n'
md+='<p align="center">\n  <a href="https://saidovpro.uz"><img src="https://img.shields.io/badge/PORTFOLIO-saidovpro.uz-d4ff3f?style=for-the-badge&labelColor=0e0f0e" alt="Portfolio"></a>\n  <a href="https://t.me/saidovsnr"><img src="https://img.shields.io/badge/TELEGRAM-saidovsnr-d4ff3f?style=for-the-badge&labelColor=0e0f0e&logo=telegram&logoColor=white" alt="Telegram"></a>\n</p>\n'
open('README.md','w').write(md)
