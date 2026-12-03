exec(open('scripts/stories.py').read().split('# 1. Regata')[0])
img = Image.new('RGB', (W, H), INK); d = ImageDraw.Draw(img)
logo(img, d, 110, 0.9, BLUSH)
ks = [('tshirt-fe-paz-estrelinhas-aplicacao', 0), ('regata-slim-rose-diamond', 0), ('vestido-decotado-embutido-off', 0),
      ('cropped-max-positano-italy', 1), ('regata-nadadora-gola-polo-azul-skyway', 0), ('tshirt-vim-para-que-tenham-vida-aplicacao', 0)]
for n, (k, i) in enumerate(ks):
    img.paste(foto(k, i, (330, 330), 0.3), (30 + (n % 3) * 345, 250 + (n // 3) * 345))
centro(d, 980, 'ENCOMENDAS DE NATAL', sans(34, 'Medium'), ROSE, sp=7)
centro(d, 1040, 'último dia', serif(130, True), BLUSH)
centro(d, 1220, 'hoje, quinta-feira, 03/12', serif(54), BLUSH)
d.line((W / 2 - 90, 1320, W / 2 + 90, 1320), fill=ROSE, width=2)
centro(d, 1355, 'Encomendando hoje,', sans(36), BLUSH)
centro(d, 1405, 'a sua peça chega antes do Natal.', sans(36), BLUSH)
selo(d, (W // 2, 1510), 'Escolha pelo site ou me chame', sans(34, 'Medium'), BLUSH, INK, (40, 22))
rodape(d, 1680, ROSE)
img.save(f'{OUT}/7-ultimo-dia.jpg', quality=92)
print('ok')
