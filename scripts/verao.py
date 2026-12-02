import sys; sys.argv=['x']
exec(open('scripts/stories.py').read().split('# 1. Regata')[0])
W2, H2 = 1080, 1350
OUT2 = 'marketing/grupo'; os.makedirs(OUT2, exist_ok=True)

def post(nome, titulo, sub, itens, cols, rows, bg=BLUSH, legenda=None, preco=None, cy=0.35):
    img = Image.new('RGB', (W2, H2), bg); d = ImageDraw.Draw(img)
    def c(y, t, f, fill=INK, sp=0):
        if sp:
            ws=[d.textlength(ch,font=f) for ch in t]; tot=sum(ws)+sp*(len(t)-1); x=W2/2-tot/2
            for ch,w in zip(t,ws): d.text((x,y),ch,font=f,fill=fill); x+=w+sp
        else: d.text((W2/2,y),t,font=f,fill=fill,anchor='ma')
    # logo
    lw=56; L=LOGO.resize((lw,int(LOGO.height*lw/LOGO.width)),Image.LANCZOS); f=serif(36,True); tw=d.textlength('Bem me Quero',font=f)
    x0=(W2-(lw+12+tw))/2; img.paste(L,(int(x0),40),L); d.text((x0+lw+12,40+L.height/2),'Bem me Quero',font=f,fill=INK,anchor='lm')
    c(110, titulo, serif(76, True)); c(212, sub, sans(26,'Medium'), MUT, sp=4)
    top, bottom, g, m = 270, 1185, 14, 36
    lab = 40 if legenda else 0
    cw = (W2 - 2*m - g*(cols-1)) // cols; ch = (bottom - top - g*(rows-1)) // rows - lab
    for n,(k,i,*rest) in enumerate(itens):
        x = m + (n%cols)*(cw+g); y = top + (n//cols)*(ch+lab+g)
        img.paste(foto(k, i, (cw, ch), cy), (x, y))
        if rest: d.text((x+cw/2, y+ch+8), rest[0], font=sans(23), fill=INK, anchor='ma')
    if preco: 
        tw=d.textlength(preco,font=serif(40,w=600)); d.rounded_rectangle((W2/2-tw/2-30,1200,W2/2+tw/2+30,1262),radius=40,fill=INK); d.text((W2/2,1208),preco,font=serif(40,w=600),fill=BG,anchor='ma')
        c(1280, 'flavia386.github.io/bem-me-quero  ·  (47) 99693-1378', sans(24), MUT)
    else:
        c(1215, 'flavia386.github.io/bem-me-quero', sans(28,'Medium'), MUT); c(1255, 'WhatsApp (47) 99693-1378', sans(26), MUT)
    img.save(f'{OUT2}/{nome}.jpg', quality=92)

post('1-croppeds-verao','Croppeds de verão','PRAIA, SOL E VIAGEM',
  [('cropped-max-i-need-vitamin-sea',1),('cropped-max-trancoso',0),('cropped-max-limoncello',0),
   ('cropped-max-positano-italy',1),('cropped-max-amalfi-coast',0),('cropped-max-sol-na-alma',0)],3,2,preco='R$ 49,90')
post('2-regatas','Regatas pro calor','GOLA POLO R$ 69,90  ·  SOHO R$ 59,90',
  [('regata-nadadora-gola-polo-bege-concha',0,'Gola polo · Bege'),('regata-nadadora-gola-polo-azul-skyway',0,'Gola polo · Azul'),
   ('regata-nadadora-gola-polo-flash-yellow',0,'Gola polo · Amarelo'),('regata-nadadora-gola-polo-laranja-rust',0,'Gola polo · Rust'),
   ('regata-embutida-soho-jelly-mint',0,'Soho · Mint'),('regata-embutida-soho-laranja-candy',0,'Soho · Laranja'),
   ('regata-embutida-soho-amarelo-saffron',0,'Soho · Saffron'),('regata-embutida-soho-areia-queimada',0,'Soho · Areia')],4,2,bg=BG,legenda=True,cy=0.3)
post('3-tshirts-praia','T-shirts de praia','PRA CURTIR O VERÃO INTEIRO',
  [('tshirt-ursinha-life-is-better-at-the-beach',1),('tshirt-coconut-beach-sunset-time',1),('tshirt-limao-sciliano',1),
   ('tshirt-max-palm-beach',1),('tshirt-max-italian-summer',1),('tshirt-summer-vibes',1)],3,2,preco='a partir de R$ 49,90')
post('4-canelados','Cor de verão','CANELADOS AZUL E AMARELO',
  [('tshirt-canelada-azul-blue-beach',0,'T-shirt · R$ 49,90'),('tshirt-canelada-amarelo-solarium',0,'T-shirt · R$ 49,90'),
   ('vestido-tubo-com-mangas-canelado-azul-blue-beach',0,'Vestido · R$ 69,90'),('vestido-tubo-com-mangas-canelado-amarelo-solarium',0,'Vestido · R$ 69,90')],4,1,bg=BG,legenda=True,cy=0.3)
print('ok')
