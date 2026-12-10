exec(open('scripts/stories.py').read().split('# 1. Regata')[0])
# 1. destaque
img = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(img)
img.paste(foto('tshirt-pawparazzi', 1, (W, 1200), 0.35), (0, 0))
centro(d, 1255, 'PARA QUEM AMA CACHORRO', sans(28, 'Medium'), MUT, sp=6)
centro(d, 1300, 'Pet lovers', serif(104, True), INK)
centro(d, 1440, 'T-shirts de cachorrinho · Pawparazzi', sans(32), MUT)
selo(d, (W // 2, 1515), 'R$ 49,90', serif(52, w=600))
rodape(d, 1660)
img.save(f'{OUT}/9-cachorros-1.jpg', quality=92)
# 2. grade de estampas
img = Image.new('RGB', (W, H), BLUSH); d = ImageDraw.Draw(img)
logo(img, d, 70, 0.8)
centro(d, 150, 'Escolha a sua', serif(84, True), INK)
centro(d, 265, 'T-SHIRTS DE CACHORRINHO', sans(30, 'Medium'), MUT, sp=4)
ks = [('tshirt-cachorrinha-simply-chic', 1, 'Simply Chic'), ('tshirt-cachorrinha-bolsa-cuteness', 1, 'Cuteness'),
      ('tshirt-charm-cachorrinho-na-bolsa', 1, 'Charm'), ('tshirt-cachorrinho-listras-good-vibes', 1, 'Good Vibes'),
      ('tshirt-cachorrinho-sunny-darling', 1, 'Sunny Darling'), ('tshirt-cachorrinhos-iconic', 1, 'Iconic')]
cw, ch, g, x0, y0 = 480, 370, 24, (W - 2 * 480 - 24) // 2, 340
for n, (k, i, nm) in enumerate(ks):
    x = x0 + (n % 2) * (cw + g); y = y0 + (n // 2) * (ch + 62)
    img.paste(foto(k, i, (cw, ch), 0.45), (x, y))
    d.text((x + cw / 2, y + ch + 12), nm, font=sans(26), fill=INK, anchor='ma')
centro(d, 1640, 'R$ 49,90 · e muitos outros modelos no site', sans(28, 'Medium'), INK)
rodape(d, 1695)
img.save(f'{OUT}/9-cachorros-2.jpg', quality=92)
# 3. looks
img = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(img)
logo(img, d, 70, 0.8)
centro(d, 150, 'Fofura no look', serif(84, True), INK)
centro(d, 265, 'COMBINA COM JEANS, SHORT E SAIA', sans(28, 'Medium'), MUT, sp=4)
ks = [('tshirt-cachorrinho-candy-mood', 0, 'Candy Mood · R$ 49,90'), ('tshirt-cachorrinha-fancy', 0, 'Fancy · R$ 49,90'),
      ('tshirt-cachorrinhas-fashion', 0, 'Fashion · R$ 49,90'), ('tshirt-max-cachorrinhos-sweet-paws', 0, 'Sweet Paws · R$ 59,90')]
cw, ch, g, x0, y0 = 480, 560, 24, (W - 2 * 480 - 24) // 2, 340
for n, (k, i, nm) in enumerate(ks):
    x = x0 + (n % 2) * (cw + g); y = y0 + (n // 2) * (ch + 80)
    img.paste(foto(k, i, (cw, ch), 0.3), (x, y))
    d.text((x + cw / 2, y + ch + 14), nm, font=sans(26), fill=INK, anchor='ma')
rodape(d, 1665)
img.save(f'{OUT}/9-cachorros-3.jpg', quality=92)
print('ok')
