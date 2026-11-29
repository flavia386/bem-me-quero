"""Baixa as fotos dos produtos do fornecedor que estão ativos no Supabase
e salva em img/ts/<slug>.jpg (só as que ainda não existem)."""
import io, json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

SB_URL = "https://wnmanbsujoronbfwjulh.supabase.co"
SB_KEY = os.environ["SB_KEY"]
BASE = "https://www.tshirteria.com"
DEST = "img/ts"
os.makedirs(DEST, exist_ok=True)

itens = []
for off in range(0, 50000, 1000):
    req = urllib.request.Request(SB_URL + f"/rest/v1/rpc/lista_fotos_fornecedor?offset={off}&limit=1000", data=b"{}",
        headers={"apikey": SB_KEY, "Authorization": "Bearer " + SB_KEY, "Content-Type": "application/json"})
    lote = json.load(urllib.request.urlopen(req, timeout=60))
    itens += lote
    if len(lote) < 1000:
        break
print("produtos ativos:", len(itens))

def baixar(it):
    out = f"{DEST}/{it['slug']}.jpg"
    if os.path.exists(out):
        return "ok"
    url = it["img_url"] if it["img_url"].startswith("http") else BASE + it["img_url"]
    for tentativa in range(3):
        try:
            raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read()
            im = Image.open(io.BytesIO(raw))
            if im.mode in ("RGBA", "LA", "P"):
                im = im.convert("RGBA")
                bg = Image.new("RGB", im.size, (255, 255, 255))
                bg.paste(im, mask=im.split()[-1])
                im = bg
            else:
                im = im.convert("RGB")
            im.save(out, "JPEG", quality=82, optimize=True, progressive=True)
            return "novo"
        except Exception as e:
            time.sleep(2)
    return "erro"

with ThreadPoolExecutor(8) as ex:
    res = list(ex.map(baixar, itens))
print({k: res.count(k) for k in set(res)})
