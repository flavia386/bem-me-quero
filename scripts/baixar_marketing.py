# Baixa as fotos grandes das peças listadas em scripts/marketing.txt para marketing/src/<id>/
import json, os, urllib.request
det = json.load(open('data/detalhes.json'))
ids = [l.strip() for l in open('scripts/marketing.txt') if l.strip() and not l.startswith('#')]
for k in ids:
    out = f'marketing/src/{k}'; os.makedirs(out, exist_ok=True)
    for v in det.get(k, []):
        for i, p in enumerate(v['img']):
            url = 'https://www.tshirteria.com/media/uploads/' + p[len('fotos/'):]
            dest = f'{out}/{i}.jpg'
            if os.path.exists(dest): continue
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                open(dest, 'wb').write(urllib.request.urlopen(req, timeout=60).read())
                print('ok', dest)
            except Exception as e: print('erro', url, e)
