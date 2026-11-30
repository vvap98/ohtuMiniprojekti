from viitetyypit import VIITETYYPIT
class App:
    def __init__(self, viittaus_kirjasto, io):
        self.viittaus_kirjasto = viittaus_kirjasto
        self.io = io
    #TODO älä salli puuttuvia pakollisia kenttiä. Varmista että avaimet uniikkeja jne
    def run(self):
        self.io.write("Tervetuloa viittauskirjastoon!")
        while True:
            komento = self.io.read("Anna komento (lisaa, poista, nayta, lopeta, luo bibtex): ")
            if komento == "lisaa":
                tyyppi = self.io.read("Anna tyyppi (" + ", ".join(VIITETYYPIT) + "): ")
                if tyyppi not in VIITETYYPIT:
                    self.io.write("Tuntematon tyyppi.")
                    continue

                avain = self.io.read("Anna avain: ").strip()
                while not avain:
                   avain = self.io.read("Avain ei voi olla tyhjä: ").strip()

                kentat = {}
                for kentta in VIITETYYPIT[tyyppi]["pakolliset"]:
                    arvo = self.io.read(kentta + " (pakollinen): ").strip()
                    while not arvo:
                        arvo = self.io.read(kentta + " ei voi olla tyhjä: ").strip()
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
            elif komento == "nayta":
                for viite in self.viittaus_kirjasto.viitteet:
                    self.io.write(viite)
            elif komento == "luo bibtex":
                self.viittaus_kirjasto.luo_bibtex()
            elif komento == "lopeta":
                return
            else:
                self.io.write("Tuntematon komento.")
