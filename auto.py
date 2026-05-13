from abc import ABC, abstractmethod


class Auto(ABC):

    def __init__(self, rendszam: str, tipus: str, berleti_dij: int):
        if not rendszam.strip():
            raise ValueError("A rendszám nem lehet üres.")
        if not tipus.strip():
            raise ValueError("A típus nem lehet üres.")
        if berleti_dij <= 0:
            raise ValueError("A bérleti díj nem lehet 0 vagy negatív.")

        self.__rendszam = rendszam.strip().upper()
        self.__tipus = tipus.strip()
        self.__berleti_dij = berleti_dij

    @property
    def rendszam(self) -> str:
        return self.__rendszam

    @rendszam.setter
    def rendszam(self, ertek: str):
        if not ertek.strip():
            raise ValueError("A rendszám nem lehet üres.")
        self.__rendszam = ertek.strip().upper()

    @property
    def tipus(self) -> str:
        return self.__tipus

    @tipus.setter
    def tipus(self, ertek: str):
        if not ertek.strip():
            raise ValueError("A típus nem lehet üres.")
        self.__tipus = ertek.strip()

    @property
    def berleti_dij(self) -> int:
        return self.__berleti_dij

    @berleti_dij.setter
    def berleti_dij(self, ertek: int):
        if ertek <= 0:
            raise ValueError("A bérleti díj nem lehet 0 vagy negatív.")
        self.__berleti_dij = ertek

    @abstractmethod
    def leiras(self) -> str:
        pass

    def __str__(self) -> str:
        return self.leiras()
