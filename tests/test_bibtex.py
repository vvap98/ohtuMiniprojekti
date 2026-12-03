import unittest
from lahdeviittaus import Lahdeviittaus
from bibtex import Bibtex

class TestLahdeviittaus(unittest.TestCase):

    def setUp(self):
        self.bibtex = Bibtex()
        self.kirja1 = Lahdeviittaus("book", "testavain1", 
                                    {"title": "Kirjanotsikko",
                                    "author": "testkirjoittaja1",
                                    "publisher": "kustantaja",
                                    "year": "2000"})
        self.kirja2 = Lahdeviittaus("book", "testavain2", 
                                    {"title": "Kirjanotsikko", 
                                    "author": "testkirjoittaja2",
                                    "publisher": "kustantaja1",
                                    "year": "2020"})

    def test_palauttaa_tyhjan_jos_ei_viitteita(self):
        self.assertEqual(self.bibtex.muodosta_bibtex([]), "")

    def test_muodostaa_bibtex_useasta_viitteesta(self):
        viitteet = [self.kirja1, self.kirja2]

        tulos = self.bibtex.muodosta_bibtex(viitteet)

        odotettu = (
            "@book{testavain1,\n"
            "  title = {Kirjanotsikko},\n"
            "  author = {testkirjoittaja1},\n"
            "  publisher = {kustantaja},\n"
            "  year = {2000}\n"
            "}\n\n"
            "@book{testavain2,\n"
            "  title = {Kirjanotsikko},\n"
            "  author = {testkirjoittaja2},\n"
            "  publisher = {kustantaja1},\n"
            "  year = {2020}\n"
            "}\n\n"
        )

        self.assertEqual(tulos, odotettu)