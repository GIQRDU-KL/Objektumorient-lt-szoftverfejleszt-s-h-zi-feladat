from auto import Auto


class Teherauto(Auto):

    def __init__(self, rendszam: str, tipus: str, berleti_dij: int, teherbiras_kg: int):
        super().__init__(rendszam, tipus, berleti_dij)
        if teherbiras_kg <= 0:
            raise ValueError("A teherbírás nem lehet 0 vagy negatív.")
        self.__teherbiras_kg = teherbiras_kg

    @property
    def teherbiras_kg(self) -> int:
        return self.__teherbiras_kg

    @teherbiras_kg.setter
    def teherbiras_kg(self, ertek: int):
        if ertek <= 0:
            raise ValueError("A teherbírás nem lehet 0 vagy negatív.")
        self.__teherbiras_kg = ertek

    def leiras(self) -> str:
        return (f"Teherautó - Rendszám: {self.rendszam}, \n"
                f"\tTípus: {self.tipus}, \n"
                f"\tTeherbírás: {self.__teherbiras_kg} kg, \n"
                f"\tBérleti díj: {self.berleti_dij} Ft/nap\n")
