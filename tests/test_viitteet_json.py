import os
import tempfile
import unittest

from viitteet_json import JsonHandler
from lahdeviittaus import Lahdeviittaus

class TestJsonHandler(unittest.TestCase):
    def setUp(self):
        self.vanha_hakemisto = os.getcwd()
        self.tmp = tempfile.TemporaryDirectory()
        os.chdir(self.tmp.name)
        self.handler = JsonHandler()
        self.kirja1 = Lahdeviittaus("book", "testavain1", {"author": "testkirjoittaja1", "year": "2000"})
        self.kirja2 = Lahdeviittaus("book", "testavain2", {"author": "testkirjoittaja2", "year": "2020"})

    def tearDown(self):
        os.chdir(self.vanha_hakemisto)
        self.tmp.cleanup()

    def test_lataa_palauttaa_tyhjan_listan_jos_tiedostoa_ei_ole(self):
        self.assertEqual(self.handler.lataa(), [])

    def test_tallennettu_sisalto_on_tyhja(self):
        self.handler.tallenna([])

        sisalto = self.handler.lataa()

        self.assertEqual(sisalto, [])

    def test_tallennettu_sisalto_on_oikea(self):
        self.handler.tallenna([self.kirja1])

        sisalto = self.handler.lataa()

        self.assertEqual(sisalto, 
            [
                {
                    "tyyppi": "book",
                    "avain": "testavain1",
                    "kentat": {"author": "testkirjoittaja1", "year": "2000"}
                }
            ]
        )

    def test_tallenna_useampi_ja_lataa_kaikki(self):
        viitteet = [
            self.kirja1,
            self.kirja2
        ]

        self.handler.tallenna(viitteet)
        ladatut = self.handler.lataa()

        self.assertEqual(len(ladatut), 2)
        self.assertEqual(ladatut, 
            [
                {
                    "tyyppi": "book",
                    "avain": "testavain1",
                    "kentat": {"author": "testkirjoittaja1", "year": "2000"}
                },
                {
                    "tyyppi": "book",
                    "avain": "testavain2",
                    "kentat": {"author": "testkirjoittaja2", "year": "2020"}
                }
            ]
        )

    def test_tallenna_ylikirjoittaa_vanhan_sisallon(self):
        self.handler.tallenna([self.kirja1])

        self.handler.tallenna([self.kirja2])

        ladatut = self.handler.lataa()
        self.assertEqual(len(ladatut), 1)
