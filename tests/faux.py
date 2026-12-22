"""Transport de laboratoire : rend ce qu'on lui dit, note ce qu'on lui demande."""

from portolan.transport import Echange


class Faux:
    def __init__(self, *reponses):
        self.reponses, self.urls = list(reponses), []

    def lire(self, url, accept="*/*", intervalle=0.0):
        self.urls.append(url)
        r = self.reponses.pop(0) if len(self.reponses) > 1 else self.reponses[0]
        statut, corps = r(url) if callable(r) else r
        return Echange(url, accept, "2026-12-22T00:00:00Z", statut, corps)


def met(total, ids=None):
    import json

    return 200, json.dumps({"total": total, "objectIDs": ids})


def rijks(total, ids=(), suivante=None):
    import json

    j = {"partOf": {"totalItems": total}, "orderedItems": [{"id": f"https://id.rijksmuseum.nl/{i}"} for i in ids]}
    return 200, json.dumps(j | ({"next": {"id": suivante}} if suivante else {}))


def bnf(total, arks=(), diag=""):
    ns = 'xmlns:srw="http://www.loc.gov/zing/srw/" xmlns:sd="http://www.loc.gov/zing/srw/diagnostic/" xmlns:dc="http://purl.org/dc/elements/1.1/"'
    d = f"<srw:diagnostics><sd:diagnostic><sd:uri>{diag}</sd:uri></sd:diagnostic></srw:diagnostics>" if diag else ""
    recs = "".join(f"<srw:record><srw:recordData><dc:title>Titre {a}</dc:title></srw:recordData>"
                   f"<srw:recordIdentifier>{a}</srw:recordIdentifier></srw:record>" for a in arks)
    return 200, (f"<srw:searchRetrieveResponse {ns}><srw:numberOfRecords>{total}</srw:numberOfRecords>"
                 f"<srw:records>{recs}</srw:records>{d}</srw:searchRetrieveResponse>")
