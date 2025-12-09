import requests
import os

QUERY_ENDPOINT = "https://query.wikidata.org/sparql"
HEADERS = {
    "Accept": "application/sparql-results+json"
}

QUERY = """
SELECT ?item ?itemLabel ?itemDescription ?enArticle WHERE {
  ?item wdt:P31 wd:Q318.  # instance of galaxy
  FILTER NOT EXISTS {
    ?roArticle schema:about ?item;
               schema:isPartOf <https://ro.wikipedia.org/>.
  }
  OPTIONAL {
    ?enArticle schema:about ?item;
               schema:isPartOf <https://en.wikipedia.org/>.
  }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
LIMIT 20
"""

def fetch_galaxies():
    response = requests.get(QUERY_ENDPOINT, headers=HEADERS, params={'query': QUERY})
    return response.json()['results']['bindings']

def generate_stub(label, description, en_url):
    return f"""== {label} ==
'''{label}''' este un obiect astronomic. {description if description else ''}

{{{{Infocaseta galaxie}}}}

== Vezi și ==
* [[Listă de galaxii]]
* [[Galaxie]]

== Legături externe ==
* [https://www.wikidata.org/wiki/ Wikidata]
{f"* [https://en.wikipedia.org/wiki/{label.replace(' ', '_')} Wikipedia în engleză]" if en_url else ''}

[[Categorie:Galaxii]]
"""

def main():
    data = fetch_galaxies()
    os.makedirs("galaxies_output", exist_ok=True)
    for entry in data:
        label = entry['itemLabel']['value']
        description = entry.get('itemDescription', {}).get('value', '')
        en_url = entry.get('enArticle', {}).get('value', '')
        stub = generate_stub(label, description, en_url)
        filename = os.path.join("output", f"{label.replace('/', '_')}.txt")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(stub)
        print(f"✅ Generated stub for: {label}")

if __name__ == "__main__":
    main()
