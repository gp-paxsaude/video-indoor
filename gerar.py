import sys,math,subprocess
from pathlib import Path
RAIZ=Path(__file__).parent
from PIL import Image,ImageDraw,ImageFont
W,H,F=1920,1080,30
def font(s,w=800): return ImageFont.truetype(str(RAIZ/f"fontes/m{w}.ttf"),s)
def rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
VE,VD,AZ,AZD,MENTA,FUNDO,TINTA,AM=map(rgb,["#00A896","#008575","#0D7C91","#0a5e6e","#E6F6F4","#f4f9f8","#11272b","#FFB84D"])
WH=(255,255,255)
def grad(a,b):
    m=Image.linear_gradient("L").resize((W,H))
    return Image.composite(Image.new("RGB",(W,H),b),Image.new("RGB",(W,H),a),m)
LIGHT=grad(FUNDO,MENTA); DARK=grad(AZ,AZD)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def layer(base,t,delay,fn):
    a=ease((t-delay)/0.6)
    if a<=0: return
    l=Image.new("RGBA",(W,H)); fn(ImageDraw.Draw(l),int((1-a)*40))
    l.putalpha(l.getchannel("A").point(lambda v:int(v*a))); base.paste(l,(0,0),l)
def text(img,t,delay,s,y,size,color,w=800):
    layer(img,t,delay,lambda d,o:d.text((W/2,y+o),s,font=font(size,w),fill=color,anchor="mm"))
def pill(img,t,delay,s,y,bg,fg,size=36):
    def f(d,o):
        tw=d.textlength(s,font=font(size,700))
        d.rounded_rectangle((W/2-tw/2-40,y-size+o,W/2+tw/2+40,y+size+o),size,fill=bg)
        d.text((W/2,y+o),s,font=font(size,700),fill=fg,anchor="mm")
    layer(img,t,delay,f)
def chips(img,t,delay,items,y):
    d0=ImageDraw.Draw(img); ft=font(42,700)
    ws=[d0.textlength(i,font=ft)+80 for i in items]; x=(W-sum(ws)-30*(len(ws)-1))/2
    for k,(i,wd) in enumerate(zip(items,ws)):
        def f(d,o,x=x,i=i,wd=wd):
            d.rounded_rectangle((x,y-48+o,x+wd,y+48+o),48,fill=WH,outline=VE,width=4)
            d.text((x+wd/2,y+o),i,font=ft,fill=AZD,anchor="mm")
        layer(img,t,delay+k*0.25,f); x+=wd+30
BRAND="CLÍNICA ESMERALDA"
def head(img,t,label,dark=False):
    pill(img,t,0,BRAND,110,WH if dark else VD,AZD if dark else WH,30)
    pill(img,t,0.2,label,230,AM,TINTA,34)

def s_intro(i,t):
    head(i,t,"BEM-VINDO",True)
    text(i,t,.4,"Que bom ter você aqui",490,104,WH)
    text(i,t,1.0,"Acompanhe a chamada pelo painel.",640,52,WH,500)
    text(i,t,1.6,"Valorize o que te faz viver feliz",820,44,MENTA,700)
def s_quiz(i,t):
    head(i,t,"MITO OU VERDADE?")
    text(i,t,.4,"“Só preciso beber água",430,82,TINTA)
    text(i,t,.4,"quando sinto sede.”",535,82,TINTA)
    if t<7:
        def f(d,o):
            d.ellipse((900,680,1020,800),fill=AZ); d.text((960,740),str(max(1,math.ceil(7-t))),font=font(60),fill=WH,anchor="mm")
        layer(i,t,1.5,f)
    else:
        pill(i,t,7,"MITO",710,VD,WH,60)
        text(i,t,7.5,"A sede já é um aviso. Beba água ao longo do dia.",860,46,AZD,700)
def s_breath(i,t):
    head(i,t,"ENQUANTO ESPERA",True)
    text(i,t,.3,"Respire com a gente",340,70,WH)
    c=(t%8)/8; inh=c<.5
    k=(1-math.cos(2*math.pi*c))/2; r=100+k*150
    d=ImageDraw.Draw(i)
    d.ellipse((960-r-30,680-r-30,960+r+30,680+r+30),outline=VE,width=6)
    d.ellipse((960-r,680-r,960+r,680+r),fill=MENTA)
    d.text((960,680),"Inspire" if inh else "Solte",font=font(46),fill=AZD,anchor="mm")
def s_esp(i,t):
    head(i,t,"AQUI VOCÊ ENCONTRA")
    text(i,t,.4,"Cuidado em um só lugar",380,82,TINTA)
    chips(i,t,.8,["Clínica Médica","Cardiologia","Pediatria","Ginecologia"],560)
    chips(i,t,1.8,["Psicologia","Nutrição","Laboratório","Ultrassonografia"],690)
    chips(i,t,2.8,["Eletrocardiograma","MAPA 24h","Holter 24h"],820)
def s_eyes(i,t):
    head(i,t,"DICA PARA OS OLHOS",True)
    text(i,t,.4,"Regra 20-20-20",430,110,WH)
    text(i,t,1.2,"A cada 20 minutos de tela, olhe para algo",620,52,WH,500)
    text(i,t,1.2,"a 6 metros de distância por 20 segundos.",695,52,WH,500)
    text(i,t,3.0,"Que tal começar agora?",850,48,AM,700)
def s_cta(i,t):
    head(i,t,"AGENDE SUA CONSULTA")
    text(i,t,.4,"Fale com a recepção",420,86,TINTA)
    pill(i,t,1.0,"WhatsApp (69) 99964-4856",600,VD,WH,58)
    text(i,t,1.6,"Segunda a sexta, 08h às 17h · Sábado sob agenda",760,42,AZD,700)
    text(i,t,2.0,"Av. Carlos Dorneje, 261 · Seringal · Pimenta Bueno",830,38,TINTA,500)

scenes=[(s_intro,False,True,7),(s_quiz,True,False,12),(s_breath,False,True,16),(s_esp,True,False,10),(s_eyes,False,True,9),(s_cta,True,False,10)]
def frame(fn,light,dur,t):
    img=(LIGHT if light else DARK).copy(); fn(img,t)
    a=min(1,t/0.4,(dur-t)/0.4)
    return img if a>=1 else Image.blend(Image.new("RGB",(W,H),AZD),img,max(0,a))
if sys.argv[1:]==["preview"]:
    sheet=Image.new("RGB",(1920,1620))
    for n,(fn,l,_,d) in enumerate(scenes):
        sheet.paste(frame(fn,l,d,d-1).resize((960,540)),((n%2)*960,(n//2)*540))
    sheet.save("previa.png")
else:
    p=subprocess.Popen("ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 30 -i - -c:v libx264 -preset veryfast -crf 23 -pix_fmt yuv420p -movflags +faststart".split()+[str(RAIZ/"site/painel.mp4")],stdin=subprocess.PIPE)
    for fn,l,_,d in scenes:
        for n in range(d*F): p.stdin.write(frame(fn,l,d,n/F).tobytes())
    p.stdin.close(); assert p.wait()==0
