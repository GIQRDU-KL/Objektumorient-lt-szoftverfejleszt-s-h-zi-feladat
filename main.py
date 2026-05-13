from datetime import date, timedelta

from szemelyauto import Szemelyauto
from teherauto import Teherauto
from autokolcsonzo import (
    Autokolcsonzo,
    AutoNemTalalhatoError,
    AutoNemElerhetoError,
    BerlesNemTalalhatoError,
)


def elokeszites() -> Autokolcsonzo:
    kolcsonzo = Autokolcsonzo("Laci Autókölcsönzője")

    kolcsonzo.auto_hozzaadasa(Szemelyauto("ABC-123", "Toyota Corolla", 12000, 5))
    kolcsonzo.auto_hozzaadasa(Szemelyauto("DEF-456", "Volkswagen Golf", 14000, 5))
    kolcsonzo.auto_hozzaadasa(Teherauto("GHI-789", "Ford Transit", 20000, 1500))

    ma = date.today()
    kolcsonzo.auto_berlese("ABC-123", "Kovács János", ma + timedelta(days=1))
    kolcsonzo.auto_berlese("ABC-123", "Nagy Béla", ma + timedelta(days=2))
    kolcsonzo.auto_berlese("DEF-456", "Szabó Anna", ma + timedelta(days=1))
    kolcsonzo.auto_berlese("GHI-789", "Tóth Péter", ma + timedelta(days=3))

    return kolcsonzo


def datum_bekerese() -> date:
    datum_str = input("Add meg a dátumot (ÉÉÉÉ-HH-NN formátumban): ").strip()
    try:
        ev, ho, nap = datum_str.split("-")
        return date(int(ev), int(ho), int(nap))
    except (ValueError, IndexError):
        raise ValueError("Érvénytelen dátum formátum. A helyes formátum: ÉÉÉÉ-HH-NN")


def autok_kiirasa(kolcsonzo: Autokolcsonzo) -> None:
    print("\nElérhető autók:\n")
    if not kolcsonzo.autok:
        print("Nincsenek autók a rendszerben.")
        return
    for auto in kolcsonzo.autok:
        print(f"  - {auto}")


def auto_berlese_menu(kolcsonzo: Autokolcsonzo) -> None:
    print("\nAutó bérlése:\n")
    autok_kiirasa(kolcsonzo)
    try:
        rendszam = input("\nAdd meg a bérelni kívánt autó rendszámát: ").strip()
        berlo_neve = input("Add meg a bérlő nevét: ").strip()
        datum = datum_bekerese()

        ar = kolcsonzo.auto_berlese(rendszam, berlo_neve, datum)
        print(f"\nSikeres bérlés! A bérlés ára: {ar} Ft")

    except (AutoNemTalalhatoError, AutoNemElerhetoError) as e:
        print(f"\nHiba: {e}")
    except ValueError as e:
        print(f"\nÉrvénytelen adat: {e}")


def berles_lemondasa_menu(kolcsonzo: Autokolcsonzo) -> None:
    print("\nBérlés lemondása:\n")
    berlesek_kiirasa(kolcsonzo)

    if not kolcsonzo.berlesek:
        return

    try:
        rendszam = input("\nAdd meg a lemondani kívánt bérlés autójának rendszámát: ").strip()
        datum = datum_bekerese()

        kolcsonzo.berles_lemondasa(rendszam, datum)
        print("\nA bérlés sikeresen lemondva.")

    except BerlesNemTalalhatoError as e:
        print(f"\nHiba: {e}")
    except ValueError as e:
        print(f"\nÉrvénytelen adat: {e}")


def berlesek_kiirasa(kolcsonzo: Autokolcsonzo) -> None:
    print("\nAktuális bérlések:\n")
    berlesek = kolcsonzo.berlesek_listazasa()
    if not berlesek:
        print("Jelenleg nincsenek aktív bérlések.")
        return

    berlesek_rendezve = sorted(berlesek, key=lambda b: b.datum)
    for i, berles in enumerate(berlesek_rendezve, start=1):
        print(f"  {i}. {berles}")


def menu_kiirasa() -> None:
    print("\nMenü:")
    print("1. Autó bérlése")
    print("2. Bérlés lemondása")
    print("3. Bérlések listázása")
    print("4. Autók listázása")
    print("0. Kilépés")
    print()


def main():
    try:
        kolcsonzo = elokeszites()
    except Exception as e:
        print(f"Nem sikerült előkészíteni a rendszert: {e}")
        return

    print(f"Üdvözöllek {kolcsonzo.nev} rendszerében!")

    while True:
        menu_kiirasa()
        valasztas = input("Választás: ").strip()

        if valasztas == "1":
            auto_berlese_menu(kolcsonzo)
        elif valasztas == "2":
            berles_lemondasa_menu(kolcsonzo)
        elif valasztas == "3":
            berlesek_kiirasa(kolcsonzo)
        elif valasztas == "4":
            autok_kiirasa(kolcsonzo)
        elif valasztas == "0":
            print("\nViszlát!")
            break
        else:
            print("\nÉrvénytelen választás. Kérlek 0-4 közötti számot adj meg.")


if __name__ == "__main__":
    main()
