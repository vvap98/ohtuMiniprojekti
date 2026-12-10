from urllib.parse import urlparse, unquote
import re
import bibtexparser
import requests

from viitetyypit import VIITETYYPIT

class WebScraper:

    def hae_doi_linkista(self, url):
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
                f"https://doi.org/{doi}",
                headers={
                    "Accept": "application/x-bibtex; charset=utf-8"
                },
                timeout=15
            )
            response.raise_for_status()

            return response.text

        except requests.RequestException as e:
            raise RuntimeError(f"DOI-viitteen hakeminen epäonnistui: {e}") from e

    def muunna_kentiksi(self, bibtex):

        kuukaudet = (
               "January", "February", "March", "April",
               "May", "June", "July", "August",
               "September", "October", "November", "December"
        )

        for kuukausi in kuukaudet:
            bibtex = re.sub(
                rf"(?i)(\bmonth\s*=\s*){kuukausi}\b",
                rf"\1{{{kuukausi}}}",
                bibtex
            )
        
        parser = bibtexparser.bparser.BibTexParser(common_strings=True)
        tietokanta = bibtexparser.loads(bibtex, parser=parser)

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

        for puuttuva in puuttuvat:
            arvo = input(f"Anna pakollinen kenttä '{puuttuva}': ").strip()

            while not arvo:
                arvo = input(f"Kenttä '{puuttuva}' ei voi olla tyhjä. Anna arvo: ").strip()

            viite[puuttuva] = arvo

        return tyyppi, viite
