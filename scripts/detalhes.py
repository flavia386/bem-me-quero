"""Abre a página de cada produto do fornecedor e guarda, para cada cor,
o nome da cor e até 4 fotos grandes em data/detalhes.json.
As fotos são servidas pelo próprio site em /fotos/... (proxy do Netlify)."""
import json, os, re, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser

SB_URL = "https://wnmanbsujoronbfwjulh.supabase.co"
SB_KEY = os.environ["SB_KEY"]
BASE = "https://www.tshirteria.com"
OUT = "data/detalhes.json"
os.makedirs("data", exist_ok=True)
MAX_FOTOS = 4

def get(url, tries=3):
    for t in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", "ignore")
        except Exception:
            time.sleep(2 + t * 2)
    return ""

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.cores = []; self.fotos = []
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "a" and "btn-color" in (a.get("class") or "") and a.get("href"):
            self.cores.append((a.get("title") or "", a["href"]))
        if tag == "img":
            m = re.search(r"media/uploads/(variations/[^\"'?]+\.(?:jpe?g|png|webp))", a.get("src") or "", re.I)
            if m and m.group(1) not in self.fotos:
                self.fotos.append(m.group(1))

def parse(html):
    p = P(); p.feed(html); return p

def nome_cor(t):
    t = re.sub(r"\s+\d{2,}$", "", t.strip())
    return t.title() if t else "Única"

itens = []
for off in range(0, 50000, 1000):
    req = urllib.request.Request(SB_URL + f"/rest/v1/rpc/lista_produtos_fornecedor?offset={off}&limit=1000", data=b"{}",
        headers={"apikey": SB_KEY, "Authorization": "Bearer " + SB_KEY, "Content-Type": "application/json"})
    lote = json.load(urllib.request.urlopen(req, timeout=60)); itens += lote
    if len(lote) < 1000: break

dados = json.load(open(OUT)) if os.path.exists(OUT) else {}
forcar = os.environ.get("FORCAR") == "1"
pend = [i for i in itens if forcar or i["slug"] not in dados]
print("produtos:", len(itens), "pendentes:", len(pend))

def detalhar(it):
    html = get(BASE + it["href"])
    if not html: return it["slug"], None
    p = parse(html)
    cores = []
    vistos = set()
    for titulo, href in (p.cores or [("", it["href"])]):
        if href in vistos: continue
        vistos.add(href)
        if href.rstrip("/") == it["href"].rstrip("/"):
            fotos = p.fotos
        else:
            h2 = get(BASE + href); fotos = parse(h2).fotos if h2 else []
        if fotos:
            cores.append({"c": nome_cor(titulo), "img": ["fotos/" + f for f in fotos[:MAX_FOTOS]]})
    return it["slug"], cores or None

feitos = 0
with ThreadPoolExecutor(8) as ex:
    for slug, cores in ex.map(detalhar, pend):
        if cores: dados[slug] = cores
        feitos += 1
        if feitos % 250 == 0:
            print("processados", feitos); json.dump(dados, open(OUT, "w"), ensure_ascii=False, separators=(",", ":"))
ativos = {i["slug"] for i in itens}
dados = {k: v for k, v in dados.items() if k in ativos}
json.dump(dados, open(OUT, "w"), ensure_ascii=False, separators=(",", ":"))
print("com detalhes:", len(dados), "cores:", sum(len(v) for v in dados.values()), "fotos:", sum(len(c["img"]) for v in dados.values() for c in v))
