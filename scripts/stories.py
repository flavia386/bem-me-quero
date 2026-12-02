from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
import os

W, H = 1080, 1920
BG = (253, 246, 243); BLUSH = (246, 229, 223); INK = (74, 42, 34); MUT = (138, 100, 88); ROSE = (217, 160, 143)
SRC = 'marketing/src'; OUT = 'marketing/status'; os.makedirs(OUT, exist_ok=True)
PF = '/tmp/fonts/PlayfairDisplay%5Bwght%5D.ttf'; PFI = '/tmp/fonts/PlayfairDisplay-Italic%5Bwght%5D.ttf'
POP = '/usr/share/fonts/truetype/google-fonts/Poppins-{}.ttf'
LOGO = Image.open('lotus-brown.png').convert('RGBA')

def serif(s, it=False, w=500):
    f = ImageFont.truetype(PFI if it else PF, s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def sans(s, wt='Regular'): return ImageFont.truetype(POP.format(wt), s)

def foto(k, i, size, cy=0.45):
    im = Image.open(f'{SRC}/{k}/{i}.jpg').convert('RGB')
    im = ImageOps.fit(im, size, Image.LANCZOS, centering=(0.5, cy))
    return im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))

def centro(d, y, txt, f, fill=INK, x=W // 2, sp=0):
    if sp:
        ws = [d.textlength(c, font=f) for c in txt]; tot = sum(ws) + sp * (len(txt) - 1); cx = x - tot / 2
        for c, w in zip(txt, ws): d.text((cx, y), c, font=f, fill=fill); cx += w + sp
        return
    d.text((x, y), txt, font=f, fill=fill, anchor='ma')

def logo(img, d, y, s=1.0, cor=INK):
    lw = int(70 * s); L = LOGO.resize((lw, int(LOGO.height * lw / LOGO.width)), Image.LANCZOS)
    if cor != INK:
        a = L.split()[3]; L = Image.new('RGBA', L.size, cor + (255,)); L.putalpha(a)
    f = serif(int(44 * s), it=True); tw = d.textlength('Bem me Quero', font=f); gap = 14 * s
    x0 = (W - (lw + gap + tw)) / 2
    img.paste(L, (int(x0), int(y)), L)
    d.text((x0 + lw + gap, y + L.height / 2), 'Bem me Quero', font=f, fill=cor, anchor='lm')

def rodape(d, y=1800, cor=MUT):
    centro(d, y, 'flavia386.github.io/bem-me-quero', sans(30, 'Medium'), cor)
    centro(d, y + 44, 'WhatsApp (47) 99693-1378', sans(28), cor)

def selo(d, xy, txt, f, bg=INK, fg=BG, pad=(34, 16)):
    x, y = xy; tw = d.textlength(txt, font=f); a, b, c, e = f.getbbox(txt)
    d.rounded_rectangle((x - tw / 2 - pad[0], y, x + tw / 2 + pad[0], y + e + pad[1] * 2 - 4), radius=60, fill=bg)
    d.text((x, y + pad[1] - 2), txt, font=f, fill=fg, anchor='ma')

# 1. Regata alça fina — foto grande
def s1():
    img = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(img)
    img.paste(foto('regata-slim-rose-diamond', 0, (W, 1200), 0.3), (0, 0))
    centro(d, 1255, 'NOVIDADE NA LOJA', sans(28, 'Medium'), MUT, sp=6)
    centro(d, 1300, 'Regata alça fina', serif(96, True), INK)
    centro(d, 1435, 'a básica que combina com tudo · 11 cores', sans(32), MUT)
    selo(d, (W // 2, 1515), 'R$ 59,90', serif(52, w=600))
    rodape(d, 1660)
    img.save(f'{OUT}/1-regata-alca-fina.jpg', quality=92)

# 2. Regata — cores
def s2():
    img = Image.new('RGB', (W, H), BLUSH); d = ImageDraw.Draw(img)
    logo(img, d, 70, 0.8)
    centro(d, 150, 'Uma pra cada dia', serif(84, True), INK)
    centro(d, 265, 'REGATA ALÇA FINA · R$ 59,90', sans(30, 'Medium'), MUT, sp=4)
    ks = [('regata-slim-preta', 1), ('regata-slim-off-white', 3), ('regata-slim-rose-diamond', 1),
          ('regata-slim-azul-mar-egeu', 1), ('regata-slim-laranja-siena', 1), ('regata-slim-verde-oriente', 1)]
    nomes = ['Preta', 'Off White', 'Rosé', 'Azul Mar Egeu', 'Laranja Siena', 'Verde Oriente']
    cw, ch, g, x0, y0 = 480, 370, 24, (W - 2 * 480 - 24) // 2, 340
    for n, ((k, i), nm) in enumerate(zip(ks, nomes)):
        x = x0 + (n % 2) * (cw + g); y = y0 + (n // 2) * (ch + 62)
        img.paste(foto(k, i, (cw, ch), 0.4), (x, y))
        d.text((x + cw / 2, y + ch + 12), nm, font=sans(26), fill=INK, anchor='ma')
    centro(d, 1640, '+ branca, cinza, soft peach, stone green e marrom', sans(27), MUT)
    rodape(d, 1695)
    img.save(f'{OUT}/2-regata-cores.jpg', quality=92)

# 3. Vestido off white — Réveillon
def s3():
    img = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(img)
    img.paste(foto('vestido-decotado-embutido-off', 1, (W, 1230), 0.25), (0, 0))
    centro(d, 1275, 'PARA AS FESTAS', sans(28, 'Medium'), MUT, sp=6)
    centro(d, 1320, 'Branco pra virar o ano', serif(84, True), INK)
    centro(d, 1445, 'Vestido Decotado Embutido · Off White', sans(32), MUT)
    selo(d, (W // 2, 1515), 'R$ 79,90', serif(52, w=600))
    rodape(d, 1660)
    img.save(f'{OUT}/3-vestido-reveillon.jpg', quality=92)

# 4. Vestidos
def s4():
    img = Image.new('RGB', (W, H), BLUSH); d = ImageDraw.Draw(img)
    logo(img, d, 70, 0.8)
    centro(d, 150, 'Vestidos', serif(96, True), INK)
    centro(d, 280, 'NATAL, RÉVEILLON E O VERÃO INTEIRO', sans(28, 'Medium'), MUT, sp=4)
    ks = [('vestido-decotado-embutido-marrom-cynnamom', 1, 'Decotado · Cynnamon', '79,90'),
          ('vestido-tubo-com-mangas-rosa-seco', 1, 'Tubo com mangas · Rosa', '69,90'),
          ('vestido-gola-polo-azul-bebe', 0, 'Gola polo · Azul bebê', '94,90'),
          ('vestido-midi-nadador-soft-peach', 3, 'Midi nadador · Peach', '79,90')]
    cw, ch, g, x0, y0 = 480, 540, 24, (W - 2 * 480 - 24) // 2, 360
    for n, (k, i, nm, pr) in enumerate(ks):
        x = x0 + (n % 2) * (cw + g); y = y0 + (n // 2) * (ch + 100)
        img.paste(foto(k, i, (cw, ch), 0.3), (x, y))
        d.text((x + cw / 2, y + ch + 12), nm, font=sans(26), fill=INK, anchor='ma')
        d.text((x + cw / 2, y + ch + 48), 'R$ ' + pr, font=sans(28, 'Medium'), fill=INK, anchor='ma')
    rodape(d, 1665)
    img.save(f'{OUT}/4-vestidos.jpg', quality=92)

# 5. T-shirts de Natal
def s5():
    img = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(img)
    logo(img, d, 70, 0.8)
    centro(d, 150, 'T-shirts de Natal', serif(88, True), INK)
    centro(d, 275, 'PRA USAR NA CEIA OU PRESENTEAR', sans(28, 'Medium'), MUT, sp=4)
    img.paste(foto('tshirt-vim-para-que-tenham-vida-aplicacao', 0, (528, 960), 0.35), (0, 360))
    img.paste(foto('tshirt-fe-paz-estrelinhas-aplicacao', 0, (528, 960), 0.35), (552, 360))
    centro(d, 1350, 'Vim para que tenham vida  ·  Fé, paz, saúde', sans(28), MUT)
    centro(d, 1400, '+ Um Rei se tornou um bebê, Existe um milagre e outras', sans(27), MUT)
    selo(d, (W // 2, 1480), 'R$ 49,90', serif(52, w=600))
    rodape(d, 1650)
    img.save(f'{OUT}/5-tshirts-natal.jpg', quality=92)

# 6. Prazo — encomendas até amanhã
def s6():
    img = Image.new('RGB', (W, H), INK); d = ImageDraw.Draw(img)
    logo(img, d, 110, 0.9, BLUSH)
    # faixa de fotos
    ks = [('tshirt-um-rei-se-tornou-um-bebe-coroa-aplicacao', 0), ('regata-slim-rose-diamond', 3), ('vestido-decotado-embutido-off', 0)]
    for n, (k, i) in enumerate(ks):
        img.paste(foto(k, i, (330, 520), 0.35), (30 + n * 345, 290))
    centro(d, 900, 'ENCOMENDAS DE NATAL', sans(34, 'Medium'), ROSE, sp=7)
    centro(d, 975, 'até amanhã', serif(120, True), BLUSH)
    centro(d, 1140, 'quinta-feira, 03/12', serif(60), BLUSH)
    d.line((W / 2 - 90, 1260, W / 2 + 90, 1260), fill=ROSE, width=2)
    centro(d, 1300, 'Encomendando até amanhã,', sans(36), BLUSH)
    centro(d, 1350, 'a sua peça chega antes do Natal.', sans(36), BLUSH)
    selo(d, (W // 2, 1480), 'Escolha pelo site ou me chame', sans(34, 'Medium'), BLUSH, INK, (40, 22))
    rodape(d, 1680, ROSE)
    img.save(f'{OUT}/6-prazo-natal.jpg', quality=92)

for f in (s1, s2, s3, s4, s5, s6): f()
print('ok')
