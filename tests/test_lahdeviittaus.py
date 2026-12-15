import unittest
from lahdeviittaus import Lahdeviittaus

class TestLahdeviittaus(unittest.TestCase):

    def setUp(self):
        self.kirja_kentat = {
        "author": "Lönnrot, Elias",
        "title": "Kalevala",
        "publisher": "SKS",
        "year": "1835",
    }

    def test_konstruktori_tallentaa_tiedot(self):
        viite = Lahdeviittaus("book", "kalevala1835", self.kirja_kentat)

        self.assertEqual(viite.tyyppi, "book")
        self.assertEqual(viite.avain, "kalevala1835")
        self.assertEqual(viite.kentat, self.kirja_kentat)

    def test_tuntematon_tyyppi_heittaa_virheen(self):
        with self.assertRaises(ValueError):
            Lahdeviittaus("ei_ole_tyyppi", "avain1", {})
    def test_ei_puuttuvia_kun_kaikki_pakolliset_on_annettu(self):
        viite = Lahdeviittaus("book", "kalevala1835", self.kirja_kentat)

        self.assertEqual(viite.puuttuvat_pakolliset(), [])

    def test_puuttuva_pakollinen_kentta_palautetaan(self):
        del self.kirja_kentat["publisher"]
        viite = Lahdeviittaus("book", "kalevala1835", self.kirja_kentat)

        self.assertEqual(viite.puuttuvat_pakolliset(), ["publisher"])

    def test_tyhja_pakollinen_kentta_lasketaan_puuttuvaksi(self):
        self.kirja_kentat["title"] = ""
        viite = Lahdeviittaus("book", "kalevala1835", self.kirja_kentat)

        self.assertEqual(viite.puuttuvat_pakolliset(), ["title"])

    def test_kaikki_pakolliset_puuttuvat_tyhjasta_sanakirjasta(self):
        viite = Lahdeviittaus("book", "kalevala1835", {})

        self.assertEqual(
            viite.puuttuvat_pakolliset(),
            ["author", "title", "publisher", "year"],
        )

    def test_valinnaisen_kentan_puuttuminen_ei_haittaa(self):
        viite = Lahdeviittaus("book", "kalevala1835", self.kirja_kentat)

        self.assertNotIn("note", viite.kentat)
        self.assertEqual(viite.puuttuvat_pakolliset(), [])

    def test_misc_ei_vaadi_mitaan(self):
        viite = Lahdeviittaus("misc", "joku", {})

        self.assertEqual(viite.puuttuvat_pakolliset(), [])

    def test_pakolliset_riippuvat_tyypista(self):
        # article vaatii journalin, book ei
        viite = Lahdeviittaus("article", "a1", {
            "author": "X", "title": "Y", "year": "2026"
        })

        self.assertEqual(viite.puuttuvat_pakolliset(), ["journal"])

    def test_str_sisaltaa_avaimen_tyypin_ja_kentat(self):
        viite = Lahdeviittaus("book", "kalevala1835", self.kirja_kentat)

        teksti = str(viite)

        self.assertIn("[kalevala1835]", teksti)
        self.assertIn("(book)", teksti)
        self.assertIn("author: Lönnrot, Elias", teksti)
        self.assertIn("year: 1835", teksti)

    def test_str_tarkka_muoto(self):
        viite = Lahdeviittaus("misc", "k1", {"title": "Testi", "year": "2026"})

        self.assertEqual(str(viite), "[k1] (misc) title: Testi" + "\n" +"year: 2026" + "\n")