exec(open('scripts/stories.py').read().split('# 1. Regata')[0])
img = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(img)
img.paste(foto('tshirt-max-cachorrinho-limone-amore', 1, (W, 1200), 0.35), (0, 0))
centro(d, 1255, 'O MELHOR AMIGO NA ESTAMPA', sans(28, 'Medium'), MUT, sp=6)
centro(d, 1300, 'Amor de pet', serif(104, True), INK)
centro(d, 1440, 'T-shirt Max Cachorrinho Limone Amore', sans(32), MUT)
selo(d, (W // 2, 1515), 'R$ 59,90', serif(52, w=600))
rodape(d, 1660)
img.save(f'{OUT}/10-cachorros-1.jpg', quality=92)

img = Image.new('RGB', (W, H), BLUSH); d = ImageDraw.Draw(img)
logo(img, d, 70, 0.8)
centro(d, 150, 'Mais fofura', serif(84, True), INK)
centro(d, 265, 'T-SHIRTS DE CACHORRINHO', sans(30, 'Medium'), MUT, sp=4)
ks = [('tshirt-fluffy-besties-cachorrinhos', 1, 'Fluffy Besties'), ('tshirt-ice-cream-shop-cachorrinho', 1, 'Ice Cream Shop'),
      ('tshirt-amore-cachorrinhos-pizza', 1, 'Amore'), ('tshirt-cachorrinhos-summer-besties', 1, 'Summer Besties'),
      ('tshirt-cachorrinho-spotted-in-style', 1, 'Spotted in Style'), ('tshirt-cachorrinho-the-cutest-christmas', 1, 'Cutest Christmas')]
cw, ch, g, x0, y0 = 480, 370, 24, (W - 2 * 480 - 24) // 2, 340
for n, (k, i, nm) in enumerate(ks):
    x = x0 + (n % 2) * (cw + g); y = y0 + (n // 2) * (ch + 62)
    img.paste(foto(k, i, (cw, ch), 0.45), (x, y))
    d.text((x + cw / 2, y + ch + 12), nm, font=sans(26), fill=INK, anchor='ma')
centro(d, 1640, 'R$ 49,90 · e muitos outros modelos no site', sans(28, 'Medium'), INK)
rodape(d, 1695)
img.save(f'{OUT}/10-cachorros-2.jpg', quality=92)

img = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(img)
logo(img, d, 70, 0.8)
centro(d, 150, 'Do seu jeito', serif(84, True), INK)
centro(d, 265, 'LEVE, CONFORTÁVEL E CHEIA DE ESTILO', sans(28, 'Medium'), MUT, sp=4)
ks = [('tshirt-fluffy-besties-cachorrinhos', 0, 'Fluffy Besties · R$ 49,90'), ('tshirt-ice-cream-shop-cachorrinho', 0, 'Ice Cream Shop · R$ 49,90'),
      ('tshirt-amore-cachorrinhos-pizza', 0, 'Amore · R$ 49,90'), ('tshirt-cachorrinho-spotted-in-style', 0, 'Spotted in Style · R$ 49,90')]
cw, ch, g, x0, y0 = 480, 560, 24, (W - 2 * 480 - 24) // 2, 340
for n, (k, i, nm) in enumerate(ks):
    x = x0 + (n % 2) * (cw + g); y = y0 + (n // 2) * (ch + 80)
    img.paste(foto(k, i, (cw, ch), 0.3), (x, y))
    d.text((x + cw / 2, y + ch + 14), nm, font=sans(26), fill=INK, anchor='ma')
rodape(d, 1665)
img.save(f'{OUT}/10-cachorros-3.jpg', quality=92)
print('ok')
