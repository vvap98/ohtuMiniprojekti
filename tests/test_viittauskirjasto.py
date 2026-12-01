import unittest
import os
import tempfile
from viittauskirjasto import Viittauskirjasto

class TestViittauskirjasto(unittest.TestCase):
    def setUp(self):
        self.alkuperainen_kansio = os.getcwd()
        self.tmp = tempfile.TemporaryDirectory()
        os.chdir(self.tmp.name)
        os.makedirs("data")
        self.kirjasto = Viittauskirjasto()
        self.kirja = {
            "author": "Lönnrot, Elias",
            "title": "Kalevala",
            "publisher": "SKS",
            "year": "1835",
        }

    def tearDown(self):
        os.chdir(self.alkuperainen_kansio)
        self.tmp.cleanup()


    def test_uusi_kirjasto_on_tyhja(self):
        self.assertEqual(self.kirjasto.viitteet, [])


    def test_lisaa_viite_lisaa_listaan(self):
        self.kirjasto.lisaa_viite("book", "kalevala1835", self.kirja)

        self.assertEqual(len(self.kirjasto.viitteet), 1)
        self.assertEqual(self.kirjasto.viitteet[0].avain, "kalevala1835")
        self.assertEqual(self.kirjasto.viitteet[0].kentat, self.kirja)

    def test_lisaa_useita_viitteita(self):
        self.kirjasto.lisaa_viite("book", "a1", self.kirja)
        self.kirjasto.lisaa_viite("book", "a2", self.kirja)

        self.assertEqual([v.avain for v in self.kirjasto.viitteet], ["a1", "a2"])

    def test_lisaa_viite_tuntemattomalla_tyypilla_heittaa_virheen(self):
        with self.assertRaises(ValueError):
            self.kirjasto.lisaa_viite("ei_tyyppi", "a1", {})

        self.assertEqual(self.kirjasto.viitteet, [])

    def test_viite_sailyy_uudelleenkaynnistyksen_yli(self):
        self.kirjasto.lisaa_viite("book", "kalevala1835", self.kirja)

        uusi_kirjasto = Viittauskirjasto()

        self.assertEqual(len(uusi_kirjasto.viitteet), 1)
        viite = uusi_kirjasto.viitteet[0]
        self.assertEqual(viite.tyyppi, "book")
        self.assertEqual(viite.avain, "kalevala1835")
        self.assertEqual(viite.kentat, self.kirja)

    def test_skandit_sailyvat_tallennuksessa(self):
        self.kirjasto.lisaa_viite("book", "k1", self.kirja)

        uusi_kirjasto = Viittauskirjasto()

        self.assertEqual(uusi_kirjasto.viitteet[0].kentat["author"], "Lönnrot, Elias")

    def test_lataus_toimii_vaikka_tiedostoa_ei_ole(self):
        self.assertFalse(os.path.exists("data/viitteet.json"))
        self.assertEqual(Viittauskirjasto().viitteet, [])

    def test_poista_viite_poistaa_oikean_viitteen(self):
        self.kirjasto.lisaa_viite("book", "a1", self.kirja)
        self.kirjasto.lisaa_viite("book", "a2", self.kirja)

        self.kirjasto.poista_viite("a2")

        self.assertEqual([v.avain for v in self.kirjasto.viitteet], ["a1"])

    def test_poista_viite_palauttaa_true_kun_poisto_onnistuu(self):
        self.kirjasto.lisaa_viite("book", "a1", self.kirja)

        self.assertTrue(self.kirjasto.poista_viite("a1"))

    def test_poista_olematon_viite_palauttaa_false(self):
        self.kirjasto.lisaa_viite("book", "a1", self.kirja)

        self.assertFalse(self.kirjasto.poista_viite("ei_ole"))
        self.assertEqual(len(self.kirjasto.viitteet), 1)

    def test_poisto_tallentuu_tiedostoon(self):
        self.kirjasto.lisaa_viite("book", "a1", self.kirja)
        self.kirjasto.lisaa_viite("book", "a2", self.kirja)
        self.kirjasto.poista_viite("a1")

        uusi_kirjasto = Viittauskirjasto()

        self.assertEqual([v.avain for v in uusi_kirjasto.viitteet], ["a2"])

    def test_haku_osittaisella_hakusanalla(self):
        self.kirjasto.lisaa_viite("book", "kalevala1835", self.kirja)

        tulokset = self.kirjasto.hae("author", "Lönn")

        self.assertEqual(len(tulokset), 1)

    def test_haku_palauttaa_kaikki_osumat(self):
        self.kirjasto.lisaa_viite("book", "a1", self.kirja)
        self.kirjasto.lisaa_viite("book", "a2", self.kirja)

        tulokset = self.kirjasto.hae("year", "1835")

        self.assertEqual(len(tulokset), 2)

    def test_haku_virheellisestä_kentasta(self):
        self.kirjasto.lisaa_viite("book", "a1", self.kirja)

        tulokset = self.kirjasto.hae("editor", "Matti")

        self.assertEqual(tulokset, [])

    def test_haku_tyhjalla_hakusanalla(self):
        self.kirjasto.lisaa_viite("book", "a1", self.kirja)

        tulokset = self.kirjasto.hae("author", "")

        self.assertEqual(len(tulokset), 1)

    def test_haku_ei_loyda_osumia(self):
        self.kirjasto.lisaa_viite("book", "a1", self.kirja)

        tulokset = self.kirjasto.hae("author", "Tuntematon")

        self.assertEqual(tulokset, [])

    def test_haku_tyhjasta_kirjastosta(self):
        tulokset = self.kirjasto.hae("author", "Lönnrot")

        self.assertEqual(tulokset, [])
