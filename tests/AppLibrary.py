from app import App
from viittauskirjasto import Viittauskirjasto
from web_scraper import WebScraper


class StubIO:
    """Korvaa oikean käyttöliittymän: syötteet annetaan listasta, tulosteet kerätään talteen."""

    def __init__(self):
        self.inputs = []
        self.outputs = []

    def add_input(self, arvo):
        self.inputs.append(arvo)

    def read(self, prompt=""):
        if not self.inputs:
            raise AssertionError(
                f"Syötteet loppuivat kesken kysymykseen: '{prompt}'. Tulosteet: {self.outputs}"
            )
        return self.inputs.pop(0)

    def write(self, teksti):
        self.outputs.append(str(teksti))

TESTI_BIBTEX = """@article{Testaaja_2020,
  author = {Teppo Testaaja},
  title = {Testiartikkeli},
  journal = {Testilehti},
  year = {2020},
  volume = {1},
  number = {2},
  pages = {1--10}
}"""


class MuistiKirjasto(Viittauskirjasto):
    """Viittauskirjasto ilman JSON-tiedostoa: jokainen testi alkaa tyhjästä."""

    def lataa(self):
        self.viitteet = []

    def tallenna(self):
        pass


class ValeVerkkoScraper(WebScraper):
    """Oikea WebScraper, mutta ilman verkkokutsua."""

    def __init__(self):
        self.virhe = None
        self.bibtex = TESTI_BIBTEX

    def hae_bibtex(self, doi):
        if self.virhe:
            raise RuntimeError(self.virhe)
        return self.bibtex


class AppLibrary:
    def __init__(self):
        self._io = StubIO()
        self._scraper = ValeVerkkoScraper()

    def input(self, arvo):
        self._io.add_input(arvo)

    def haku_epaonnistuu(self, viesti):
        self._scraper.virhe = viesti

    def run_application(self):
        app = App(MuistiKirjasto(), self._io)
        app.web_scraper = self._scraper
        app.run()

    def output_should_contain(self, odotettu):
        if not any(odotettu in str(rivi) for rivi in self._io.outputs):
            raise AssertionError(
                f"Tulostetta '{odotettu}' ei löytynyt. Tulosteet: {self._io.outputs}"
            )