from datetime import date
from auto import Auto


class Berles:

    def __init__(self, auto: Auto, berlo_neve: str, datum: date):
        if not berlo_neve.strip():
            raise ValueError("A bérlő neve nem lehet üres.")
        if datum < date.today():
            raise ValueError("A bérlés dátuma nem lehet múltbeli.")

        self.__auto = auto
        self.__berlo_neve = berlo_neve.strip()
        self.__datum = datum

    @property
    def auto(self) -> Auto:
        return self.__auto

    @property
    def berlo_neve(self) -> str:
        return self.__berlo_neve

    @berlo_neve.setter
    def berlo_neve(self, ertek: str):
        if not ertek.strip():
            raise ValueError("A bérlő neve nem lehet üres.")
        self.__berlo_neve = ertek.strip()

    @property
    def datum(self) -> date:
        return self.__datum

    @datum.setter
    def datum(self, ertek: date):
        if ertek < date.today():
            raise ValueError("A bérlés dátuma nem lehet múltbeli.")
        self.__datum = ertek

    @property
    def ar(self) -> int:
        return self.__auto.berleti_dij

    def egyezik(self, rendszam: str, datum: date) -> bool:
        return (self.__auto.rendszam == rendszam.strip().upper()
                and self.__datum == datum)

    def __str__(self) -> str:
        return (f"Bérlés - Bérlő: {self.__berlo_neve}, \n"
                f"\tDátum: {self.__datum.isoformat()}, \n"
                f"\tAutó: {self.__auto.rendszam} ({self.__auto.tipus}), \n"
                f"\tÁr: {self.ar} Ft\n")