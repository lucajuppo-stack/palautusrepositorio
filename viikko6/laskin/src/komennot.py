"""Laskimen komennot command-suunnittelumallin mukaisesti.

Jokainen komento tuntee sovelluslogiikan ja osaa suorittaa itseään
vastaavan laskutoimituksen sekä kumota sen. Käyttöliittymä ei siis
tiedä, mitä yksittäinen komento tekee.
"""


def lue_luku(syote):
    """Lukee syotekentän arvon kokonaislukuna, 0 jos se ei onnistu."""
    try:
        return int(syote())
    except (TypeError, ValueError):
        return 0


class KomentoOlio:
    """Komentojen yhteinen osa.

    Muistaa arvon ennen suorittamista, jotta kumoa() osaa palauttaa
    laskimen suoritusta edeltäneeseen tilaan.
    """

    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka
        self._edellinen_arvo = None

    def suorita(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        self._suorita_komento()

    def kumoa(self):
        if self._edellinen_arvo is not None:
            self._sovelluslogiikka.aseta_arvo(self._edellinen_arvo)

    def _suorita_komento(self):
        raise NotImplementedError


class Summa(KomentoOlio):
    def __init__(self, sovelluslogiikka, syote):
        super().__init__(sovelluslogiikka)
        self._syote = syote

    def _suorita_komento(self):
        self._sovelluslogiikka.plus(lue_luku(self._syote))


class Erotus(KomentoOlio):
    def __init__(self, sovelluslogiikka, syote):
        super().__init__(sovelluslogiikka)
        self._syote = syote

    def _suorita_komento(self):
        self._sovelluslogiikka.miinus(lue_luku(self._syote))


class Nollaus(KomentoOlio):
    def _suorita_komento(self):
        self._sovelluslogiikka.nollaa()


class Kumoa:
    """Kumoaa viimeksi suoritetun komennon.

    Parametri hae_edellinen on funktio, joka palauttaa viimeksi
    suoritetun komento-olion tai None, jos kumottavaa ei ole.
    """

    def __init__(self, hae_edellinen):
        self._hae_edellinen = hae_edellinen

    def suorita(self):
        edellinen = self._hae_edellinen()

        if edellinen is not None:
            edellinen.kumoa()
