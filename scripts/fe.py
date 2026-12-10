exec(open('scripts/stories.py').read().split('# 1. Regata')[0])
img = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(img)
img.paste(foto('tshirt-sob-o-teu-manto-sigo-com-fe', 1, (W, 1200), 0.4), (0, 0))
centro(d, 1255, 'PARA VESTIR O QUE VOCÊ ACREDITA', sans(28, 'Medium'), MUT, sp=5)
centro(d, 1300, 'Coleção Fé', serif(104, True), INK)
centro(d, 1440, 'T-shirt Sob o Teu Manto, Sigo Com Fé', sans(32), MUT)
selo(d, (W // 2, 1515), 'R$ 49,90', serif(52, w=600))
rodape(d, 1660)
img.save(f'{OUT}/11-fe-1.jpg', quality=92)

img = Image.new('RGB', (W, H), BLUSH); d = ImageDraw.Draw(img)
logo(img, d, 70, 0.8)
centro(d, 150, 'Escolha a sua', serif(84, True), INK)
centro(d, 265, 'T-SHIRTS DE FÉ', sans(30, 'Medium'), MUT, sp=4)
ks = [('tshirt-deus-cuida-de-mim864152', 1, 'Deus Cuida'), ('tshirt-ursinho-sempre-com-deus', 1, 'Sempre com Deus'),
      ('tshirt-nossa-senhora-com-renda', 1, 'Nossa Senhora'), ('tshirt-flores-cristo-vive-em-mim', 1, 'Cristo Vive em Mim'),
      ('tshirt-em-cristo-eu-sou', 1, 'Em Cristo Eu Sou'), ('tshirt-floresca-na-presenca-de-deus', 1, 'Floresça')]
cw, ch, g, x0, y0 = 480, 370, 24, (W - 2 * 480 - 24) // 2, 340
for n, (k, i, nm) in enumerate(ks):
    x = x0 + (n % 2) * (cw + g); y = y0 + (n // 2) * (ch + 62)
    img.paste(foto(k, i, (cw, ch), 0.45), (x, y))
    d.text((x + cw / 2, y + ch + 12), nm, font=sans(26), fill=INK, anchor='ma')
centro(d, 1640, 'R$ 49,90 · e muitos outros modelos no site', sans(28, 'Medium'), INK)
rodape(d, 1695)
img.save(f'{OUT}/11-fe-2.jpg', quality=92)

img = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(img)
logo(img, d, 70, 0.8)
centro(d, 150, 'Fé no look', serif(84, True), INK)
centro(d, 265, 'DELICADA, CONFORTÁVEL E CHEIA DE SIGNIFICADO', sans(26, 'Medium'), MUT, sp=3)
ks = [('tshirt-gracas-e-louvores-se-deem', 0, 'Graças e Louvores · R$ 49,90'), ('tshirt-que-a-fe-seja-infinita', 0, 'Fé Infinita · R$ 49,90'),
      ('tshirt-laco-jesus-e-o-caminho', 0, 'Jesus é o Caminho · R$ 49,90'), ('tshirt-ursinho-jesus-cuida-de-cada-detalhe', 0, 'Ursinho · R$ 49,90')]
cw, ch, g, x0, y0 = 480, 560, 24, (W - 2 * 480 - 24) // 2, 340
for n, (k, i, nm) in enumerate(ks):
    x = x0 + (n % 2) * (cw + g); y = y0 + (n // 2) * (ch + 80)
    img.paste(foto(k, i, (cw, ch), 0.3), (x, y))
    d.text((x + cw / 2, y + ch + 14), nm, font=sans(26), fill=INK, anchor='ma')
rodape(d, 1665)
img.save(f'{OUT}/11-fe-3.jpg', quality=92)
print('ok')
