from urllib.parse import urlparse, unquote
import bibtexparser
import requests

from viitetyypit import VIITETYYPIT

class WebScraper:

    def hae_doi(self, url):
        parsed_url = urlparse(url)

        if parsed_url.hostname != "dl.acm.org":
            raise ValueError("Url ei ole ACM digital Library -osoite")

        if not parsed_url.path.startswith("/doi/"):
            raise ValueError("URL ei sisällä julkaisun DOI-tunnistetta")

        doi = unquote(parsed_url.path.removeprefix("/doi/"))

        return doi

    def hae_bibtex(self, doi):
        try:
            response = requests.get(
                "https://dl.acm.org/action/exportCitation",
                params={
                    "doi": doi,
                    "format": "bibtex"
                },
                headers={
                    "User-Agent": "Mozilla/5.0",
                    "Accept": "text/plain, */*"
                },
                timeout=15
            )
            response.raise_for_status()

            return response.text

        except requests.RequestException as e:
            raise RuntimeError(f"ACM-viitteen hakeminen epäonnistui: {e}")

    def muunna_kentiksi(self, bibtex):
        tietokanta = bibtexparser.loads(bibtex)

        if len(tietokanta.entries) != 1:
            raise ValueError("BibTeX-viitteen lukeminen epäonnistui.")

        viite = tietokanta.entries[0]

        tyyppi = viite.pop("ENTRYTYPE").lower()
        viite.pop("ID")

        if tyyppi not in VIITETYYPIT:
            raise ValueError(f"Tuntematon viitetyyppi: {tyyppi}")

        pakolliset = VIITETYYPIT[tyyppi]["pakolliset"]

        puuttuvat = [
            kentta for kentta in pakolliset
            if kentta not in viite or not viite[kentta].strip()
        ]

        if puuttuvat:
            raise ValueError(f"Viitteestä puuttuu pakollisia kenttiä: {', '.join(puuttuvat)}")

        return tyyppi, viite
