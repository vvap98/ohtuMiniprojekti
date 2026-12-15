*** Settings ***
Library    AppLibrary.py

*** Test Cases ***
Viite Lisataan Doilla
    Input    lisaa
    Input    doi
    Input    10.1145/3290605.3300857
    Input    avain1
    Input    k
    Input    lopeta
    Run Application
    Output Should Contain    Viite lisätty.

Haettu Bibtex Nakyy Kayttajalle
    Input    lisaa
    Input    doi
    Input    10.1145/3290605.3300857
    Input    avain1
    Input    k
    Input    lopeta
    Run Application
    Output Should Contain    Testiartikkeli

Viitetta Ei Lisata Kun Kayttaja Kieltaytyy
    Input    lisaa
    Input    doi
    Input    10.1145/3290605.3300857
    Input    avain1
    Input    ei
    Input    lopeta
    Run Application
    Output Should Contain    Viitettä ei lisätty.

Haun Epaonnistuminen Nayttaa Virheen
    Haku Epaonnistuu    DOI-viitteen hakeminen epäonnistui
    Input    lisaa
    Input    doi
    Input    10.1145/3290605.3300857
    Input    avain1
    Input    lopeta
    Run Application
    Output Should Contain    DOI-viitteen hakeminen epäonnistui

Viite Nakyy Listauksessa
    Input    lisaa
    Input    doi
    Input    10.1145/3290605.3300857
    Input    avain1
    Input    k
    Input    nayta
    Input    kaikki
    Input    lopeta
    Run Application
    Output Should Contain    Testiartikkeli
