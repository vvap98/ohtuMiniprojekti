import re

from lahdeviittaus import Lahdeviittaus
from viitteet_json import JsonHandler
from bibtex import Bibtex

class Viittauskirjasto:
    def __init__(self):
        self.viitteet = []
        self.lataa()

    def lisaa_viite(self, tyyppi, avain, kentat):
        lahde_viittaus = Lahdeviittaus(tyyppi, avain, kentat)
        if lahde_viittaus.puuttuvat_pakolliset():
            return False
        self.viitteet.append(lahde_viittaus)
        self.tallenna()
        return True

    def poista_viite(self, avain):
        poistettu = False
        for lahde_viittaus in self.viitteet:
            if lahde_viittaus.avain == avain:
                self.viitteet.remove(lahde_viittaus)
                self.tallenna()
                poistettu = True

        return poistettu

    def tallenna(self):
        json_kasittely = JsonHandler()
        json_kasittely.tallenna(self.viitteet)

    def lataa(self):
        json_kasittely = JsonHandler()
        data = json_kasittely.lataa()
        self.viitteet = []
        for d in data:
            self.viitteet.append(Lahdeviittaus(d["tyyppi"], d["avain"], d["kentat"]))

    def luo_bibtex(self):
        bib = Bibtex()
        bib.luo_bibtex(self.viitteet)

    def hae(self, rajaus, hakusana):
        tulokset = []

        for viite in self.viitteet:
            if rajaus == "avain":
                arvo = viite.avain
            elif rajaus == "tyyppi":
                arvo = viite.tyyppi
            else:
                arvo = viite.kentat.get(rajaus, "")

            if hakusana in arvo:
                tulokset.append(viite)

        return tulokset

    def tarkista_arvo(self, tyyppi, arvo):
        # tarkista, että annettu arvo on sallittu kyseiselle viitetyypille
        match tyyppi:
            case "avain":   # osaa tarkistaa DOI-muodon
                if re.match(r'^10.\d{4,9}/[-._;()/:a-zA-Z0-9]+$', arvo):
                    return "ok"
                return "Virhe! Avain ei ole DOI-muodossa"
            case "year":    # osaa tarkistaa että vuosi on kokonaisluku
                if re.match(r'^[0-9]+$', arvo):
                    return "ok"
                return "Virhe! Vuosi voi sisältää vain numeroita"
            case _:         # osaa tarkistaa että arvo ei sisällä erikoismerkkejä
                if re.match(r'^[\ \.\'\:\,\!\?a-öA-Ö0-9]+$', arvo):
                    return "ok"
                return "Virhe! Käytössä on kiellettyjä merkkejä viitetyypille " + tyyppi
