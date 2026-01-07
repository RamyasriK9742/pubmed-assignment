
import httpx, xmltodict

class PubMedService:
    BASE_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

    async def search(self, query, page, page_size):
        params = {
            "db": "pubmed",
            "term": query,
            "retstart": (page-1)*page_size,
            "retmax": page_size,
            "retmode": "json"
        }
        async with httpx.AsyncClient(timeout=10) as c:
            r = await c.get(f"{self.BASE_URL}/esearch.fcgi", params=params)
            r.raise_for_status()
            return r.json()["esearchresult"]

    async def details(self, ids):
        params = {"db": "pubmed", "id": ",".join(ids), "retmode": "xml"}
        async with httpx.AsyncClient(timeout=10) as c:
            r = await c.get(f"{self.BASE_URL}/efetch.fcgi", params=params)
            r.raise_for_status()

        data = xmltodict.parse(r.text)
        arts = data["PubmedArticleSet"].get("PubmedArticle", [])
        if not isinstance(arts, list): arts=[arts]

        out=[]
        for a in arts:
            cit=a["MedlineCitation"]; art=cit["Article"]
            pmid=cit["PMID"]["#text"]
            authors=[f"{x.get('ForeName')} {x.get('LastName')}" 
                     for x in art.get("AuthorList",{}).get("Author",[]) if x.get("LastName")]
            mesh=[m["DescriptorName"]["#text"] 
                  for m in cit.get("MeshHeadingList",{}).get("MeshHeading",[])]
            out.append({
                "pmid": pmid,
                "title": art.get("ArticleTitle"),
                "abstract": art.get("Abstract",{}).get("AbstractText"),
                "authors": authors,
                "journal": art.get("Journal",{}).get("Title"),
                "year": art.get("Journal",{}).get("JournalIssue",{}).get("PubDate",{}).get("Year"),
                "mesh_terms": mesh,
                "external_link": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
            })
        return out
