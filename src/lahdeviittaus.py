from viitetyypit import VIITETYYPIT

class Lahdeviittaus:
    def __init__(self, tyyppi, avain, kentat):
        if tyyppi not in VIITETYYPIT:
            raise ValueError(f"Tuntematon viitetyyppi: {tyyppi}")
        self.tyyppi = tyyppi
        self.avain = avain
        self.kentat = kentat

    def puuttuvat_pakolliset(self):
        puuttuvat = []
        for kentta in VIITETYYPIT[self.tyyppi]["pakolliset"]:
            if not self.kentat.get(kentta):
                puuttuvat.append(kentta)
        return puuttuvat

    def __str__(self):
        return f"[{self.avain}] ({self.tyyppi}) " + "\n".join(
            f"{nimi}: {arvo}" for nimi, arvo in self.kentat.items()
        ) + "\n"