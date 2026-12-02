from viitetyypit import VIITETYYPIT
class App:
    def __init__(self, viittaus_kirjasto, io):
        self.viittaus_kirjasto = viittaus_kirjasto
        self.io = io

    def run(self):
        self.io.write("Tervetuloa viittauskirjastoon!")
        while True:
            komento = self.io.read("Anna komento (lisaa, poista, nayta, lopeta, luo bibtex): ")
            if komento == "lisaa":
                tyyppi = self.io.read("Anna tyyppi (" + ", ".join(VIITETYYPIT) + "): ")
                if tyyppi not in VIITETYYPIT:
                    self.io.write("Tuntematon tyyppi.")
                    continue

                # pyydä käyttäjältä avain ja tarkista, että se on sallitussa
                avain = self.io.read("Anna avain: ").strip()
                tarkistus_tulos1 = self.viittaus_kirjasto.tarkista_arvo("avain", avain)
                while not tarkistus_tulos1 == "ok":
                    avain = self.io.read(tarkistus_tulos1 + ": ").strip()
                    tarkistus_tulos1 = self.viittaus_kirjasto.tarkista_arvo("avain", avain)

                # pyydä käyttäjältä pakolliset arvot, ja tarkista että ne ovat sallittuja
                kentat = {}
                for kentta in VIITETYYPIT[tyyppi]["pakolliset"]:
                    arvo = self.io.read(kentta + " (pakollinen): ").strip()
                    tarkistus_tulos2 = self.viittaus_kirjasto.tarkista_arvo(kentta, arvo)
                    while not tarkistus_tulos2 == "ok":
                        arvo = self.io.read(tarkistus_tulos2 + ": ").strip()
                        tarkistus_tulos2 = self.viittaus_kirjasto.tarkista_arvo(kentta, arvo)
                    kentat[kentta] = arvo

                for kentta in VIITETYYPIT[tyyppi]["valinnaiset"]:
                    arvo = self.io.read(kentta + " (valinnainen, enter ohittaa): ").strip()
                    if arvo:
                        kentat[kentta] = arvo

                if self.viittaus_kirjasto.lisaa_viite(tyyppi, avain, kentat):
                    self.io.write("Viite lisätty.")
                else:
                    self.io.write("Viitettä ei lisätty, pakollisia kenttiä puuttuu.")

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