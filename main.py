import random

# ======================================================================================
# 1. Základní třída Osoba
# ======================================================================================
class Osoba:
    def __init__(self, jmeno, vek):
        self.jmeno = jmeno
        self.vek = vek

    def predstav_se(self):
        """Metoda, která představí osobu."""
        print(f"Ahoj, jmenuji se {self.jmeno} a je mi {self.vek} let.")


# ======================================================================================
# 2. Podtřída Student
# ======================================================================================
class Student(Osoba):
    def __init__(self, jmeno, vek, trida):
        super().__init__(jmeno, vek)
        self.trida = trida

    def studovat(self):
        """Metoda náhodně určí, zda student dorazí do školy."""
        prisel = random.choice([True, False])
        if prisel:
            print(f"{self.jmeno} dnes přišel do školy a pilně studuje.")
        else:
            print(f"{self.jmeno} dnes do školy nepřišel.")


# ======================================================================================
# 3. Podtřída Zaměstnanec
# ======================================================================================
class Zamestnanec(Osoba):
    def __init__(self, jmeno, vek, platova_trida):
        super().__init__(jmeno, vek)
        self.platova_trida = platova_trida

    def pracovat(self):
        """Obecná metoda pro práci, přepíše se v podtřídách."""
        print(f"{self.jmeno} pracuje podle své pozice.")


# ======================================================================================
# 4. Podtřídy různých typů zaměstnanců
# ======================================================================================

class Ucitel(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, predmet):
        super().__init__(jmeno, vek, platova_trida)
        self.predmet = predmet

    def pracovat(self):
        """Metoda, která určí, zda bude učitel přísný nebo hodný."""
        prisny = random.choice([True, False])
        if prisny:
            print(f"Učitel {self.jmeno} je dnes přísný a píše se test z {self.predmet}.")
        else:
            print(f"Učitel {self.jmeno} je dnes hodný a jen opakuje látku z {self.predmet}.")


class Sekretarka(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, oddeleni):
        super().__init__(jmeno, vek, platova_trida)
        self.oddeleni = oddeleni

    def pracovat(self):
        """Metoda organizuje schůzky s náhodným výsledkem."""
        uspesnost = random.choice(["vše stihla", "nestihla všechno naplánovat", "zvládla jen polovinu"])
        print(f"Sekretářka {self.jmeno} z oddělení {self.oddeleni} dnes {uspesnost}.")


class Kuchar(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, kuchyne):
        super().__init__(jmeno, vek, platova_trida)
        self.kuchyne = kuchyne

    def pracovat(self):
        """Metoda náhodně určuje kvalitu připraveného jídla."""
        kvalita = random.choice(["vynikající", "průměrné", "nepovedené"])
        print(f"Kuchař {self.jmeno} z {self.kuchyne} kuchyně dnes připravil {kvalita} menu.")


class Uklizecka(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, smena):
        super().__init__(jmeno, vek, platova_trida)
        self.smena = smena

    def pracovat(self):
        """Metoda náhodně určí kvalitu úklidu."""
        kvalita = random.choice(["dokonalý", "dostačující", "nedostatečný"])
        print(f"Uklízečka {self.jmeno} na {self.smena} směně provedla {kvalita} úklid.")


# ======================================================================================
# 5. Aplikace – ukázka polymorfismu
# ======================================================================================
def main():
    # Vytvoření objektů různých typů
    osoby = [
        Student("Jan Novák", 18, "3.A"),
        Ucitel("Petr Dvořák", 45, 10, "Matematika"),
        Sekretarka("Jana Malá", 35, 8, "Ředitelství"),
        Kuchar("Karel Krátký", 50, 6, "Školní"),
        Uklizecka("Marie Dlouhá", 55, 5, "odpolední")
    ]

    # Polymorfismus – všechny objekty volají stejné metody, ale chovají se jinak
    for osoba in osoby:
        osoba.predstav_se()
        # Každý typ má svou vlastní pracovní nebo studijní metodu
        if isinstance(osoba, Student):
            osoba.studovat()
        elif isinstance(osoba, Zamestnanec):
            osoba.pracovat()
        print("-" * 50)


# Spuštění programu
if __name__ == "__main__":
    main()
