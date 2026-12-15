from viitetyypit import VIITETYYPIT
from web_scraper import WebScraper
class App:
    def __init__(self, viittaus_kirjasto, io):
        self.viittaus_kirjasto = viittaus_kirjasto
        self.io = io
        self.web_scraper = WebScraper()

    def run(self):
        self.io.write("Tervetuloa viittauskirjastoon!")
        while True:
            komento = self.io.read("Anna komento (lisaa, poista, nayta, lopeta, luo bibtex): ")
            if komento == "lisaa":
                tyyppi = self.io.read("Anna tyyppi (doi, linkki " + ", ".join(VIITETYYPIT) + "): ")

                if tyyppi == "doi":
                    self.doi_lisays()
                    continue

                if tyyppi == "linkki":
                    self.linkin_lisays()
                    continue

                if tyyppi not in VIITETYYPIT:
                    self.io.write("Tuntematon tyyppi.")
                    continue

                avain = self.kysy_avain()

                kentat = self.kysy_kentat(tyyppi)

                self.lisaa_kirjastoon(tyyppi, avain, kentat)

            elif komento == "poista":
                avain = self.io.read("Anna poistettavan teoksen avain: ")
                if self.viittaus_kirjasto.poista_viite(avain):
                    self.io.write("Viite poistettu.")
                else:
                    self.io.write("Viitettä ei löytynyt.")
            elif komento == "luo bibtex":
                self.viittaus_kirjasto.luo_bibtex()
            elif komento == "nayta":
                self.nayta_viitteet()
            elif komento == "lopeta":
                return
            else:
                self.io.write("Tuntematon komento.")

    def nayta_viitteet(self):
        rajaus = self.io.read("Anna rajaus (avain, tyyppi, year, author, title) tai näytä kaikki (kaikki): ")
        if rajaus == "kaikki":
            viitteet = self.viittaus_kirjasto.viitteet

        elif rajaus in ('avain', 'tyyppi', 'year', 'author', 'title'):
            hakusana = self.io.read("Anna hakusana: ")
            viitteet = self.viittaus_kirjasto.hae(rajaus, hakusana)

        else:
            self.io.write("Tuntematon hakuehto.")
            return

        if viitteet:
            for viite in viitteet:
                self.io.write(viite)
        else:
            self.io.write("Hakuehdoilla ei löytynyt viitteitä.")

    def doi_lisays(self):
        doi = self.io.read("Anna DOI: ").strip()
        doi_tarkistus = self.viittaus_kirjasto.tarkista_arvo("doi", doi)

        while not doi_tarkistus == "ok":
            doi = self.io.read(doi_tarkistus + ": ").strip()
            doi_tarkistus = self.viittaus_kirjasto.tarkista_arvo("doi", doi)

        avain = self.kysy_avain()

        while True:
            try:
                bibtex = self.web_scraper.hae_bibtex(doi)

                tyyppi, kentat = self.web_scraper.muunna_kentiksi(bibtex)
                viite = self.viittaus_kirjasto.bibtex_tulostukseksi(tyyppi, avain, kentat)
                self.io.write("Haettu BibTex: \n")
                self.io.write(viite)
                
                tyyppi, kentat = self.web_scraper.muunna_kentiksi(bibtex)

            except (ValueError, RuntimeError) as e:
                self.io.write(str(e))
                break

            vastaus = self.io.read(
                "Lisätänkö viite (kylla/ei): "
            ).strip().lower()

            if vastaus in ("kyllä", "kylla", "k"):
                self.lisaa_kirjastoon(tyyppi, avain, kentat)
                return

            self.io.write("Viitettä ei lisätty.")
            return

    def linkin_lisays(self):
        avain = self.kysy_avain()

        while True:
            url = self.io.read(
                "Anna linkki (vain ACM): "
            ).strip()

            if not url:
                return

            try:
                doi = self.web_scraper.hae_doi_linkista(url)
                bibtex = self.web_scraper.hae_bibtex(doi)

                tyyppi, kentat = self.web_scraper.muunna_kentiksi(bibtex)
                viite = self.viittaus_kirjasto.bibtex_tulostukseksi(tyyppi, avain, kentat)
                self.io.write("Haettu BibTex:\n")
                self.io.write(viite)
                
                tyyppi, kentat = self.web_scraper.muunna_kentiksi(bibtex)

            except (ValueError, RuntimeError) as e:
                self.io.write(str(e))
                continue

            vastaus = self.io.read(
                "Lisätänkö viite (kylla/ei): "
            ).strip().lower()

            if vastaus in ("kyllä", "kylla", "k"):
                self.lisaa_kirjastoon(tyyppi, avain, kentat)
                return

            self.io.write("Viitettä ei lisätty.")
            return
        

    def kysy_avain(self):
        # pyydä käyttäjältä avain ja tarkista, että se on sallitussa muodossa ja että sitä ei ole jo käytetty
        avain = self.io.read("Anna avain: ").strip()
        tarkistus_tulos = self.viittaus_kirjasto.tarkista_arvo("avain", avain)
        while not tarkistus_tulos == "ok":
            avain = self.io.read(tarkistus_tulos + ": ").strip()
            tarkistus_tulos = self.viittaus_kirjasto.tarkista_arvo("avain", avain)
        return avain

    def kysy_kentat(self, tyyppi):
        # pyydä käyttäjältä pakolliset arvot, ja tarkista että ne ovat sallittuja
        kentat = {}
        for kentta in VIITETYYPIT[tyyppi]["pakolliset"]:
            arvo = self.io.read(kentta + " (pakollinen): ").strip()
            tarkistus_tulos2 = self.viittaus_kirjasto.tarkista_arvo(kentta, arvo)
            while not tarkistus_tulos2 == "ok":
                arvo = self.io.read(tarkistus_tulos2 + ": ").strip()
                tarkistus_tulos2 = self.viittaus_kirjasto.tarkista_arvo(kentta, arvo)
            kentat[kentta] = arvo

        # pyydä käyttäjältä valinnaisest arvot
        for kentta in VIITETYYPIT[tyyppi]["valinnaiset"]:
            arvo = self.io.read(kentta + " (valinnainen, enter ohittaa): ").strip()
            if arvo:
                kentat[kentta] = arvo
        return kentat

    def lisaa_kirjastoon(self, tyyppi, avain, kentat):
        if self.viittaus_kirjasto.lisaa_viite(tyyppi, avain, kentat):
            self.io.write("Viite lisätty.")
        else:
            self.io.write("Viitettä ei lisätty, pakollisia kenttiä puuttuu.")
