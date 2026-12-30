"""Passa il sito dall'indirizzo di prova (github.io) a www.faccinauto.it.

Da lanciare UNA volta, quando il dominio è acquistato e i DNS sono impostati:
    python scripts/vai_in_produzione.py
Poi: git add -A, git commit, git push.
"""
import datetime, json, pathlib, sys

DOMINIO = "www.faccinauto.it"
PROVA = b"https://pierlucafaccin.github.io/faccin-auto"
qui = pathlib.Path(__file__).resolve().parent.parent

auto = json.loads((qui / "usato.json").read_text(encoding="utf-8"))["auto"]
if any(a.get("esempio") for a in auto):
    sys.exit("In usato.json ci sono ancora auto di esempio: toglile prima.")

for nome in ("index.html", "privacy.html", "sitemap.xml"):
    f = qui / nome
    t = f.read_bytes().replace(PROVA, b"https://" + DOMINIO.encode())
    if nome == "index.html":
        for fine in (b"\r\n", b"\n"):
            t = t.replace(b'<meta name="robots" content="noindex, nofollow">' + fine, b"")
    if nome == "sitemap.xml":
        i = t.index(b"<lastmod>") + 9
        t = t[:i] + datetime.date.today().isoformat().encode() + t[t.index(b"</lastmod>"):]
    f.write_bytes(t)

(qui / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: https://{DOMINIO}/sitemap.xml\n", encoding="utf-8")
(qui / "CNAME").write_text(DOMINIO + "\n", encoding="utf-8")

if "INSERIRE" in (qui / "privacy.html").read_text(encoding="utf-8") or "VI-000000" in (qui / "privacy.html").read_text(encoding="utf-8"):
    print("Attenzione: in privacy.html mancano ancora REA e PEC.")
print(f"Fatto: il sito ora punta a https://{DOMINIO}/")
