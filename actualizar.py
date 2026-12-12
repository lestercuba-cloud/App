import json, urllib.request, xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

FEEDS = ["https://feeds.ivoox.com/feed_fg_f1389165_filtro_1.xml"]
IT = "{http://www.itunes.com/dtds/podcast-1.0.dtd}"

def seccion(titulo):
    t = titulo.lower()
    if "musistoria" in t: return "MusiStoria"
    if "actualijazz" in t: return "Actualidad"
    return "Fondo musical"

def leer(xml):
    for i in ET.fromstring(xml).iter("item"):
        enc = i.find("enclosure")
        if enc is None: continue
        titulo = (i.findtext("title") or "").strip()
        f = parsedate_to_datetime(i.findtext("pubDate"))
        img = i.find(IT + "image")
        yield {"titulo": titulo, "seccion": seccion(titulo), "audio": enc.get("url"),
               "imagen": img.get("href") if img is not None else "",
               "fecha": f.strftime("%d/%m/%Y"), "orden": f.timestamp(),
               "duracion": i.findtext(IT + "duration") or ""}

if __name__ == "__main__":
    eps = {}
    for url in FEEDS:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        for e in leer(urllib.request.urlopen(req, timeout=60).read()):
            eps[e["audio"]] = e
    if not eps: raise SystemExit("El RSS no devolvió episodios")
    lista = sorted(eps.values(), key=lambda e: e["orden"], reverse=True)
    with open("episodios.json", "w", encoding="utf-8") as out:
        json.dump(lista, out, ensure_ascii=False)
    print(len(lista), "episodios")
