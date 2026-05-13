from auto import Auto


class Szemelyauto(Auto):

    def __init__(self, rendszam: str, tipus: str, berleti_dij: int, ferohelyek_szama: int):
        super().__init__(rendszam, tipus, berleti_dij)
        if ferohelyek_szama <= 0:
            raise ValueError("A férőhelyek száma nem lehet 0 vagy negatív.")
        self.__ferohelyek_szama = ferohelyek_szama

    @property
    def ferohelyek_szama(self) -> int:
        return self.__ferohelyek_szama

    @ferohelyek_szama.setter
    def ferohelyek_szama(self, ertek: int):
        if ertek <= 0:
            raise ValueError("A férőhelyek száma nem lehet 0 vagy negatív.")
        self.__ferohelyek_szama = ertek

    def leiras(self) -> str:
        return (f"Személyautó - Rendszám: {self.rendszam}, \n"
                f"\tTípus: {self.tipus}, \n"
                f"\tFérőhelyek: {self.__ferohelyek_szama} fő,\n"
                f"\tBérleti díj: {self.berleti_dij} Ft/nap\n")
