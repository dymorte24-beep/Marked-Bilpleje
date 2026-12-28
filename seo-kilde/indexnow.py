"""Fortæl Bing (og dermed ChatGPT-søgning, Copilot m.fl.) om sider, der lige er ændret.
ChatGPT's websøgning bygger i høj grad på Bings indeks, så nye bilplejere og bysider
kommer hurtigere med, når Bing får besked med det samme i stedet for at vente på et besøg.
Køres af GitHub Action efter natlig byg:  python3 seo-kilde/indexnow.py <filer...>
Uden filer sendes hele sitemap.xml (bruges én gang i hånden)."""
import json, os, re, sys, urllib.request

DOMÆNE = "findbilplejere.dk"
NØGLE = "db5799830e25b214c3f79d20faf8b349"  # offentlig; ligger også i /<nøgle>.txt
ROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def fil_til_url(f):
    f = f.strip()
    if f == "index.html":
        return "/"
    if f.endswith("/index.html") and f.split("/")[0] in ("bilpleje", "guide", "behandlinger", "leasing", "rengoering-af-bil", "polering-af-bil", "keramisk-coating"):
        return "/" + f[: -len("index.html")]
    return None


def main(filer):
    if filer:
        stier = sorted({u for u in map(fil_til_url, filer) if u})
    else:
        xml = open(os.path.join(ROD, "sitemap.xml"), encoding="utf-8").read()
        stier = [re.sub(r"^https://[^/]+", "", u) for u in re.findall(r"<loc>(.*?)</loc>", xml)]
    if not stier:
        print("IndexNow: ingen ændrede sider.")
        return
    data = json.dumps({
        "host": DOMÆNE, "key": NØGLE, "keyLocation": f"https://{DOMÆNE}/{NØGLE}.txt",
        "urlList": [f"https://{DOMÆNE}{s}" for s in stier][:10000],
    }).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=data,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        svar = urllib.request.urlopen(req, timeout=30)
        print("IndexNow:", svar.status, "for", len(stier), "sider")
    except Exception as e:  # må aldrig stoppe den natlige byg
        print("IndexNow fejlede (ikke kritisk):", e)


if __name__ == "__main__":
    main(sys.argv[1:])
