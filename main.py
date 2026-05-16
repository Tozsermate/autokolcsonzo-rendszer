from abc import ABC, abstractmethod
from datetime import datetime


class Auto(ABC):
    def __init__(self, rendszam, tipus, berleti_dij):
        self.rendszam = rendszam
        self.tipus = tipus
        self.berleti_dij = berleti_dij

    @abstractmethod
    def info(self):
        pass


class Szemelyauto(Auto):
    def __init__(self, rendszam, tipus, berleti_dij, ulesek_szama):
        super().__init__(rendszam, tipus, berleti_dij)
        self.ulesek_szama = ulesek_szama

    def info(self):
        return f"Személyautó | {self.rendszam} | {self.tipus} | {self.berleti_dij} Ft/nap | {self.ulesek_szama} ülés"


class Teherauto(Auto):
    def __init__(self, rendszam, tipus, berleti_dij, teherbiras):
        super().__init__(rendszam, tipus, berleti_dij)
        self.teherbiras = teherbiras

    def info(self):
        return f"Teherautó | {self.rendszam} | {self.tipus} | {self.berleti_dij} Ft/nap | {self.teherbiras} kg"


class Berles:
    def __init__(self, auto, datum):
        self.auto = auto
        self.datum = datum

    def info(self):
        return f"{self.datum} - {self.auto.info()}"


class Autokolcsonzo:
    def __init__(self, nev):
        self.nev = nev
        self.autok = []
        self.berlesek = []

    def auto_hozzaadas(self, auto):
        self.autok.append(auto)

    def auto_berles(self, rendszam, datum):
        if not self.ervenyes_datum(datum):
            print("Érvénytelen dátum!")
            return

        auto = self.auto_kereses(rendszam)

        if auto is None:
            print("Nincs ilyen rendszámú autó!")
            return

        if self.foglalt_e(rendszam, datum):
            print("Ez az autó ezen a napon már foglalt!")
            return

        berles = Berles(auto, datum)
        self.berlesek.append(berles)
        print(f"Sikeres bérlés! Ár: {auto.berleti_dij} Ft")

    def berles_lemondas(self, rendszam, datum):
        for berles in self.berlesek:
            if berles.auto.rendszam == rendszam and berles.datum == datum:
                self.berlesek.remove(berles)
                print("Bérlés sikeresen lemondva.")
                return

        print("Nem található ilyen bérlés.")

    def berlesek_listazasa(self):
        if not self.berlesek:
            print("Nincsenek aktuális bérlések.")
            return

        print("\nAktuális bérlések:")
        for berles in self.berlesek:
            print(berles.info())

    def autok_listazasa(self):
        print("\nElérhető autók:")
        for auto in self.autok:
            print(auto.info())

    def auto_kereses(self, rendszam):
        for auto in self.autok:
            if auto.rendszam == rendszam:
                return auto
        return None

    def foglalt_e(self, rendszam, datum):
        for berles in self.berlesek:
            if berles.auto.rendszam == rendszam and berles.datum == datum:
                return True
        return False

    def ervenyes_datum(self, datum):
        try:
            megadott_datum = datetime.strptime(datum, "%Y-%m-%d").date()
            mai_datum = datetime.now().date()
            return megadott_datum >= mai_datum
        except ValueError:
            return False


def rendszer_inditas():
    kolcsonzo = Autokolcsonzo("Máté Autókölcsönző")

    auto1 = Szemelyauto("ABC-123", "Suzuki Swift", 12000, 5)
    auto2 = Szemelyauto("DEF-456", "Opel Astra", 15000, 5)
    auto3 = Teherauto("GHI-789", "Ford Transit", 25000, 1200)

    kolcsonzo.auto_hozzaadas(auto1)
    kolcsonzo.auto_hozzaadas(auto2)
    kolcsonzo.auto_hozzaadas(auto3)

    mai_datum = datetime.now().date().strftime("%Y-%m-%d")

    kolcsonzo.berlesek.append(Berles(auto1, mai_datum))
    kolcsonzo.berlesek.append(Berles(auto2, mai_datum))
    kolcsonzo.berlesek.append(Berles(auto3, mai_datum))
    kolcsonzo.berlesek.append(Berles(auto1, "2099-12-31"))

    return kolcsonzo


def menu():
    kolcsonzo = rendszer_inditas()

    while True:
        print("\n--- Autókölcsönző Rendszer ---")
        print("1. Autók listázása")
        print("2. Autó bérlése")
        print("3. Bérlés lemondása")
        print("4. Bérlések listázása")
        print("5. Kilépés")

        valasztas = input("Válassz egy menüpontot: ")

        if valasztas == "1":
            kolcsonzo.autok_listazasa()

        elif valasztas == "2":
            rendszam = input("Add meg az autó rendszámát: ")
            datum = input("Add meg a bérlés dátumát ÉÉÉÉ-HH-NN formátumban: ")
            kolcsonzo.auto_berles(rendszam, datum)

        elif valasztas == "3":
            rendszam = input("Add meg az autó rendszámát: ")
            datum = input("Add meg a bérlés dátumát ÉÉÉÉ-HH-NN formátumban: ")
            kolcsonzo.berles_lemondas(rendszam, datum)

        elif valasztas == "4":
            kolcsonzo.berlesek_listazasa()

        elif valasztas == "5":
            print("Kilépés...")
            break

        else:
            print("Érvénytelen választás!")


menu()
