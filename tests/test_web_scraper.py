import unittest
from unittest.mock import patch, Mock

from web_scraper import WebScraper


class TestWebScraper(unittest.TestCase):

    def setUp(self):
        self.scraper = WebScraper()

    def test_hae_doi_linkista(self):
        url = "https://dl.acm.org/doi/10.1145/3511095.3531271"

        doi = self.scraper.hae_doi_linkista(url)

        self.assertEqual(doi, "10.1145/3511095.3531271")

    def test_hae_doi_linkista_invalid_domain(self):
        url = "https://www.google.com/doi/10.1145/3511095.3531271"

        with self.assertRaises(ValueError):
            self.scraper.hae_doi_linkista(url)

    def test_hae_doi_linkista_invalid_path(self):
        url = "https://dl.acm.org/citation/10.1145/3511095.3531271"

        with self.assertRaises(ValueError):
            self.scraper.hae_doi_linkista(url)

    @patch("web_scraper.requests.get")
    def test_hae_bibtex(self, mock_get):
        mock_response = Mock()
        mock_response.text = "@article{test, title={Test Article}}"
        mock_response.raise_for_status.return_value = None

        mock_get.return_value = mock_response

        bibtex = self.scraper.hae_bibtex("10.1145/3511095.3531271")

        self.assertEqual(bibtex, mock_response.text)
        mock_get.assert_called_once()

    def test_muunna_kentiksi(self):
        bibtex = """
        @article{example,
            author = {John Smith and Jane Doe},
            title = {Example Article},
            journal = {Example Journal},
            year = {2025}
        }
        """

        tyyppi, kentat = self.scraper.muunna_kentiksi(bibtex)

        self.assertEqual(tyyppi, "article")
        self.assertEqual(kentat["author"], "John Smith and Jane Doe")
        self.assertEqual(kentat["title"], "Example Article")
        self.assertEqual(kentat["journal"], "Example Journal")
        self.assertEqual(kentat["year"], "2025") 

    def test_muunna_kentiksi_invalid_type(self):
        bibtex = """
        @unknown{example,
            author = {John Smith and Jane Doe},
            title = {Example Article},
            journal = {Example Journal},
            year = {2025}
        }
        """

        with self.assertRaises(ValueError):
            self.scraper.muunna_kentiksi(bibtex)

    def test_muunna_kentiksi_puuttuva_kentta(self):
        bibtex = """
        @article{example,
            author = {John Smith and Jane Doe},
            title = {Example Article},
            year = {2025}
        }
        """

        with self.assertRaises(ValueError):
            self.scraper.muunna_kentiksi(bibtex)
