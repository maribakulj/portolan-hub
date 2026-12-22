"""Moissonne un ensemble du Rijksmuseum en OAI-PMH (EDM), une page à la fois : python3 moisson.py <dossier> [ensemble]
Reprend où la moisson s'est arrêtée. Une panne arrête tout. Environ cinq minutes pour l'ensemble 260250."""
import html, http.client, pathlib, re, sys, time, urllib.parse, urllib.request
OAI = "https://data.rijksmuseum.nl/oai?verb=ListRecords&"
d = pathlib.Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True)
suite, n = "metadataPrefix=edm&set=" + (sys.argv[2] if len(sys.argv) > 2 else "260250"), 0
while suite:
    f = d / f"{n}.xml"
    if not f.exists():
        for i in range(6):
            try:
                b = urllib.request.urlopen(OAI + suite, timeout=40).read().decode()
                if "</OAI-PMH>" in b and "<error" not in b: break
            except (OSError, http.client.HTTPException): pass
            time.sleep(2 + 3 * i)
        else: sys.exit(f"PANNE à la page {n}")
        f.write_text(b, encoding="utf-8")
    m = re.search(r"<resumptionToken[^>]*>([^<]+)<", f.read_text(encoding="utf-8"))
    suite, n = ("resumptionToken=" + urllib.parse.quote(html.unescape(m[1]).strip()) if m else None), n + 1
print("FINI", n, "pages")
