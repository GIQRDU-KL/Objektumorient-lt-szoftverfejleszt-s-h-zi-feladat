from datetime import date
from auto import Auto
from berles import Berles


class AutoNemTalalhatoError(Exception):
    pass

class AutoNemElerhetoError(Exception):
    pass

class BerlesNemTalalhatoError(Exception):
    pass


class Autokolcsonzo:

    def __init__(self, nev: str):
        if not nev.strip():
            raise ValueError("A kölcsönző neve nem lehet üres.")
        self.__nev = nev.strip()
        self.__autok: list[Auto] = []
        self.__berlesek: list[Berles] = []

    @property
    def nev(self) -> str:
        return self.__nev

    @property
    def autok(self) -> list[Auto]:
        return list(self.__autok)

    @property
    def berlesek(self) -> list[Berles]:
        return list(self.__berlesek)

    def auto_hozzaadasa(self, auto: Auto) -> None:
        for meglevo in self.__autok:
            if meglevo.rendszam == auto.rendszam:
                raise ValueError(f"Már van autó ezzel a rendszámmal: {auto.rendszam}")
        self.__autok.append(auto)

    def auto_keresese(self, rendszam: str) -> Auto:
        rendszam = rendszam.strip().upper()
        for auto in self.__autok:
            if auto.rendszam == rendszam:
                return auto
        raise AutoNemTalalhatoError(f"Nincs ilyen rendszámú autó: {rendszam}")

    def auto_elerheto(self, rendszam: str, datum: date) -> bool:
        for berles in self.__berlesek:
            if berles.auto.rendszam == rendszam and berles.datum == datum:
                return False
        return True

    def auto_berlese(self, rendszam: str, berlo_neve: str, datum: date) -> int:
        if datum < date.today():
            raise ValueError("Nem lehet múltbeli dátumra bérelni.")

        auto = self.auto_keresese(rendszam)

        if not self.auto_elerheto(auto.rendszam, datum):
            raise AutoNemElerhetoError(f"Az autó ({auto.rendszam}) {datum.isoformat()} napon már foglalt.")

        uj_berles = Berles(auto, berlo_neve, datum)
        self.__berlesek.append(uj_berles)
        return auto.berleti_dij

    def berles_lemondasa(self, rendszam: str, datum: date) -> None:
        rendszam = rendszam.strip().upper()
        for berles in self.__berlesek:
            if berles.auto.rendszam == rendszam and berles.datum == datum:
                self.__berlesek.remove(berles)
                return

        raise BerlesNemTalalhatoError(f"Nincs lemondható bérlés: {rendszam} - {datum.isoformat()}")

    def berlesek_listazasa(self) -> list[Berles]:
        return list(self.__berlesek)

    def __str__(self) -> str:
        return (f"{self.__nev} autókölcsönző - "
                f"{len(self.__autok)} autó, {len(self.__berlesek)} bérlés")
