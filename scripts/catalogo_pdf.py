# Gera o catálogo impresso em A4: marketing/catalogo/catalogo-bem-me-quero.pdf
import os, sys, io
sys.path.insert(0, os.path.dirname(__file__))
from catalogo_dados import SECOES
from PIL import Image, ImageOps
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
import qrcode

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.environ.get('BMQ_FONTS', '/home/claude/fonts')
G = '/usr/share/fonts/truetype/google-fonts/'
pdfmetrics.registerFont(TTFont('Serif', f'{FONTS}/Lora-MediumItalic.ttf'))
pdfmetrics.registerFont(TTFont('SerifR', f'{FONTS}/Lora-Medium.ttf'))
pdfmetrics.registerFont(TTFont('Sans', G + 'Poppins-Regular.ttf'))
pdfmetrics.registerFont(TTFont('SansL', G + 'Poppins-Light.ttf'))
pdfmetrics.registerFont(TTFont('SansM', G + 'Poppins-Medium.ttf'))
pdfmetrics.registerFont(TTFont('SansB', G + 'Poppins-Bold.ttf'))

INK = HexColor('#4a2a22'); MUT = HexColor('#8a6458'); BLUSH = HexColor('#f6e5df')
BG = HexColor('#fdf6f3'); LINE = HexColor('#ead2c9'); SUN = HexColor('#e9a23b')
W, H = 210 * mm, 297 * mm
M = 12 * mm
WHATS = '(47) 99693-1378'
SITE = 'flavia386.github.io/bem-me-quero'
LOGO = os.path.join(ROOT, 'lotus-brown.png')
# Acréscimo por peça no catálogo impresso (comissão da amiga que deixa o catálogo), pedido da Flavia em 28/12/2026
ACRESCIMO = float(os.environ.get('BMQ_ACRESCIMO', '10'))

def brl(v):
    return 'R$ ' + f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')

_cache = {}
def foto(slug, ratio=2/3):
    key = (slug, ratio)
    if key in _cache: return _cache[key]
    big = os.path.join(ROOT, 'marketing/src', slug, '0.jpg')
    src = big if os.path.exists(big) else os.path.join(ROOT, 'img/ts', slug + '.jpg')
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    w, h = im.size
    if w / h > ratio:
        nw = int(h * ratio); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w / ratio); im = im.crop((0, 0, w, nh))  # corta embaixo, preserva o rosto/estampa
    b = io.BytesIO(); im.save(b, 'JPEG', quality=90); b.seek(0)
    _cache[key] = (ImageReader(b), src == big)
    return _cache[key]

def img_round(c, slug, x, y, w, h, r=2.5 * mm):
    ir, _ = foto(slug, w / h)
    c.saveState()
    p = c.beginPath(); p.roundRect(x, y, w, h, r); c.clipPath(p, stroke=0, fill=0)
    c.drawImage(ir, x, y, w, h)
    c.restoreState()

def para(c, text, x, ytop, w, style):
    p = Paragraph(text, style); _, ph = p.wrap(w, 200 * mm); p.drawOn(c, x, ytop - ph); return ph

def fundo(c, cor=BG):
    c.setFillColor(cor); c.rect(0, 0, W, H, stroke=0, fill=1)

def logo(c, x, y, h):
    lw = h * 250 / 195
    c.drawImage(LOGO, x, y, lw, h, mask='auto'); return lw

def cabecalho(c, titulo, sub):
    y = H - M - 9 * mm
    c.setFillColor(INK); c.setFont('Serif', 26); c.drawString(M, y, titulo)
    tw = pdfmetrics.stringWidth(titulo, 'Serif', 26)
    c.setFillColor(MUT); c.setFont('SansM', 8.5); c.drawString(M + tw + 4 * mm, y + 1.2 * mm, sub.upper())
    lw = 11 * mm * 250 / 195
    logo(c, W - M - lw - pdfmetrics.stringWidth('Bem me Quero', 'Serif', 12) - 1.5 * mm, y - 2.8 * mm, 11 * mm)
    c.setFillColor(INK); c.setFont('Serif', 12); c.drawRightString(W - M, y + 1 * mm, 'Bem me Quero')
    c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(M, y - 5 * mm, W - M, y - 5 * mm)
    return y - 9 * mm

def rodape(c, n):
    c.setFillColor(MUT); c.setFont('Sans', 7.5)
    c.drawString(M, 7 * mm, f'Peça pelo WhatsApp {WHATS} · informe o número, a cor e o tamanho')
    c.drawRightString(W - M, 7 * mm, str(n))

def selo(c, x, y, cod):
    t = f'Nº {cod:03d}'
    w = pdfmetrics.stringWidth(t, 'SansB', 7) + 4 * mm
    c.setFillColor(white); c.roundRect(x, y, w, 5 * mm, 2.5 * mm, stroke=0, fill=1)
    c.setFillColor(INK); c.setFont('SansB', 7); c.drawString(x + 2 * mm, y + 1.55 * mm, t)

NOME = ParagraphStyle('n', fontName='SansM', fontSize=7.6, leading=9.2, textColor=INK)
CORES = ParagraphStyle('c', fontName='Sans', fontSize=7.3, leading=10, textColor=INK)

def pagina_grade(c, titulo, sub, itens, cod, n, verao):
    fundo(c); ytop = cabecalho(c, titulo, sub)
    cols, rows, gx, gy = 4, 3, 4.5 * mm, 4 * mm
    cw = (W - 2 * M - (cols - 1) * gx) / cols; ph = cw * 1.5; th = 15 * mm
    for i, it in enumerate(itens):
        slug, nome, preco = it
        r, k = divmod(i, cols)
        x = M + k * (cw + gx); y = ytop - r * (ph + th + gy) - ph
        img_round(c, slug, x, y, cw, ph)
        selo(c, x + 2 * mm, y + ph - 7 * mm, cod)
        if False:
            c.setFillColor(SUN); c.circle(x + cw - 5 * mm, y + ph - 4.5 * mm, 2.6 * mm, stroke=0, fill=1)
            c.setFillColor(white); c.setFont('SansB', 5.5); c.drawCentredString(x + cw - 5 * mm, y + ph - 5.4 * mm, '☀')
        hh = para(c, nome, x, y - 1.6 * mm, cw, NOME)
        c.setFillColor(INK); c.setFont('SansB', 9.5); c.drawString(x, y - 1.6 * mm - hh - 4 * mm, brl(preco + ACRESCIMO))
        cod += 1
    rodape(c, n); c.showPage(); return cod

def pagina_modelos(c, titulo, sub, itens, cod, n):
    fundo(c); ytop = cabecalho(c, titulo, sub)
    cols, rows, gx, gy = 2, 4, 6 * mm, 5 * mm
    cw = (W - 2 * M - gx) / cols
    rh = (ytop - 14 * mm - (rows - 1) * gy) / rows
    pw = rh / 1.5
    for i, (slug, nome, preco, cores) in enumerate(itens):
        r, k = divmod(i, cols)
        x = M + k * (cw + gx); y = ytop - r * (rh + gy) - rh
        c.setFillColor(white); c.setStrokeColor(LINE); c.setLineWidth(0.5)
        c.roundRect(x, y, cw, rh, 3 * mm, stroke=1, fill=1)
        img_round(c, slug, x, y, pw, rh, 3 * mm)
        selo(c, x + 2 * mm, y + rh - 7 * mm, cod)
        tx = x + pw + 4 * mm; tw = cw - pw - 7 * mm; yy = y + rh - 4 * mm
        yy -= para(c, nome, tx, yy, tw, ParagraphStyle('t', fontName='Serif', fontSize=12.5, leading=14.5, textColor=INK))
        c.setFillColor(INK); c.setFont('SansB', 11); c.drawString(tx, yy - 5.5 * mm, brl(preco + ACRESCIMO))
        yy -= 9 * mm
        rot = 'Estampa' if cores == ['Estampa única'] else f'{len(cores)} cores' if len(cores) > 1 else 'Cor'
        c.setFillColor(MUT); c.setFont('SansM', 6.8); c.drawString(tx, yy - 2.5 * mm, rot.upper()); yy -= 4 * mm
        txt = ' · '.join(cores) if cores != ['Estampa única'] else 'Estampa única, com aplicação de estrelinhas.'
        st = ParagraphStyle('cc', parent=CORES)
        # diminui a letra até caber
        for fs in (7.3, 6.9, 6.5, 6.1):
            st.fontSize = fs; st.leading = fs * 1.35
            p = Paragraph(txt, st); _, hh = p.wrap(tw, 200 * mm)
            if hh <= yy - y - 3 * mm: break
        p.drawOn(c, tx, yy - hh)
        cod += 1
    rodape(c, n); c.showPage(); return cod

def qr_img(data):
    q = qrcode.QRCode(border=1, box_size=12); q.add_data(data); q.make(fit=True)
    im = q.make_image(fill_color='#4a2a22', back_color='white').convert('RGB')
    b = io.BytesIO(); im.save(b, 'PNG'); b.seek(0); return ImageReader(b)

def capa(c):
    fundo(c, BLUSH)
    fotos = ['cropped-max-amalfi-coast', 'regata-slim-azul-mar-egeu', 'cropped-max-oahu',
             'tshirt-max-california-sunset-club', 'cropped-max-i-need-vitamin-sea', 'tshirt-bordada-gratidao-borboletas']
    cw = (W - 2 * M - 2 * 4 * mm) / 3; ph = cw * 1.5
    for i, s in enumerate(fotos):
        r, k = divmod(i, 3)
        img_round(c, s, M + k * (cw + 4 * mm), H - M - (r + 1) * ph - r * 4 * mm, cw, ph, 3 * mm)
    base = H - M - 2 * ph - 4 * mm
    lh = 26 * mm; lw = lh * 250 / 195
    logo(c, (W - lw) / 2, base - 12 * mm - lh, lh)
    c.setFillColor(INK); c.setFont('Serif', 38); c.drawCentredString(W / 2, base - 26 * mm - lh, 'Bem me Quero')
    c.setFillColor(MUT); c.setFont('SansM', 10); c.drawCentredString(W / 2, base - 34 * mm - lh, 'CATÁLOGO  ·  COLEÇÃO VERÃO')
    c.setFillColor(INK); c.setFont('Sans', 9.5)
    c.drawCentredString(W / 2, 14 * mm, f'WhatsApp {WHATS}   ·   {SITE}')
    c.showPage()

def como_comprar(c, n):
    fundo(c); ytop = cabecalho(c, 'Como comprar', 'É simples')
    passos = [
        ('Escolha', 'Ache a peça neste catálogo e anote o <b>número</b> (Nº) que aparece na foto.'),
        ('Cor e tamanho', 'Nas páginas de modelos, escolha a cor na lista. Os tamanhos estão no quadro abaixo.'),
        ('Peça no WhatsApp', f'Mande para <b>{WHATS}</b>: o número, a cor e o tamanho. Eu confirmo se tem disponível.'),
        ('Receba', 'As peças são sob encomenda e chegam em até <b>10 dias</b>. Você paga quando a peça chegar.'),
    ]
    y = ytop - 4 * mm
    st = ParagraphStyle('p', fontName='Sans', fontSize=10.5, leading=15, textColor=INK)
    for i, (t, d) in enumerate(passos, 1):
        c.setFillColor(BLUSH); c.circle(M + 7 * mm, y - 6 * mm, 7 * mm, stroke=0, fill=1)
        c.setFillColor(INK); c.setFont('Serif', 18); c.drawCentredString(M + 7 * mm, y - 8.2 * mm, str(i))
        c.setFont('SansB', 12); c.drawString(M + 19 * mm, y - 3 * mm, t)
        h = para(c, d, M + 19 * mm, y - 5 * mm, W - 2 * M - 19 * mm, st)
        y -= max(17 * mm, h + 10 * mm)
    # tamanhos
    y -= 4 * mm
    c.setFillColor(INK); c.setFont('Serif', 17); c.drawString(M, y, 'Tamanhos'); y -= 8 * mm
    linhas = [('Adulto', 'P · M · G · GG'), ('Plus size', 'G1 · G2 · G3 (em vários modelos)'), ('Infantil', '2 · 4 · 6 · 8 · 10 · 12 · 14 · 16')]
    for a, b in linhas:
        c.setFillColor(white); c.setStrokeColor(LINE); c.roundRect(M, y - 9 * mm, W - 2 * M, 10 * mm, 2.5 * mm, stroke=1, fill=1)
        c.setFillColor(INK); c.setFont('SansB', 10); c.drawString(M + 5 * mm, y - 5.5 * mm, a)
        c.setFont('Sans', 10); c.drawString(M + 40 * mm, y - 5.5 * mm, b); y -= 12 * mm
    c.setFillColor(MUT); c.setFont('Sans', 8.5)
    c.drawString(M, y - 2 * mm, 'Cores e tamanhos dependem da disponibilidade no dia do pedido. Na dúvida sobre o tamanho, me chama que eu ajudo.')
    y -= 14 * mm
    # bloco de anotação
    c.setFillColor(INK); c.setFont('Serif', 17); c.drawString(M, y, 'Meu pedido'); y -= 6 * mm
    cols = [('Nº', 20), ('Peça', 86), ('Cor', 50), ('Tam.', 30)]
    x = M; c.setFont('SansM', 8.5); c.setFillColor(MUT)
    for t, w in cols: c.drawString(x + 2 * mm, y - 4.5 * mm, t.upper()); x += w * mm
    c.setStrokeColor(LINE); c.setLineWidth(0.7)
    for i in range(6):
        yy = y - 7 * mm - i * 9 * mm
        c.line(M, yy - 9 * mm, W - M, yy - 9 * mm)
    rodape(c, n); c.showPage()

def contracapa(c):
    fundo(c, BLUSH)
    lh = 30 * mm; lw = lh * 250 / 195
    logo(c, (W - lw) / 2, H - 70 * mm - lh, lh)
    c.setFillColor(INK); c.setFont('Serif', 34); c.drawCentredString(W / 2, H - 86 * mm - lh, 'Bem me Quero')
    c.setFont('Sans', 11); c.setFillColor(MUT)
    c.drawCentredString(W / 2, H - 96 * mm - lh, 'Tem muito mais peças no site. Aponte a câmera:')
    q = 58 * mm
    c.setFillColor(white); c.roundRect((W - q) / 2 - 5 * mm, 92 * mm - 5 * mm, q + 10 * mm, q + 10 * mm, 4 * mm, stroke=0, fill=1)
    c.drawImage(qr_img('https://' + SITE + '/'), (W - q) / 2, 92 * mm, q, q)
    c.setFillColor(INK); c.setFont('SansB', 15); c.drawCentredString(W / 2, 70 * mm, 'WhatsApp ' + WHATS)
    c.setFont('Sans', 10.5); c.drawCentredString(W / 2, 62 * mm, SITE)
    c.setFillColor(MUT); c.setFont('Sans', 8)
    c.drawCentredString(W / 2, 18 * mm, 'Preços de dezembro de 2026, sujeitos a alteração. Fotos ilustrativas.')
    c.showPage()

def main(out):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    c = canvas.Canvas(out, pagesize=(W, H)); c.setTitle('Catálogo Bem me Quero'); c.setAuthor('Bem me Quero')
    capa(c); como_comprar(c, 2)
    cod, n = 1, 3
    for titulo, sub, estilo, itens in SECOES:
        if estilo == 'grade': cod = pagina_grade(c, titulo, sub, itens, cod, n, titulo == 'Verão')
        else: cod = pagina_modelos(c, titulo, sub, itens, cod, n)
        n += 1
    contracapa(c); c.save()
    pequenas = [s for s, (_, big) in _cache.items() if not big]
    print('páginas', n, 'itens', cod - 1, 'fotos pequenas', len(pequenas))

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'marketing/catalogo/catalogo-bem-me-quero.pdf'))
