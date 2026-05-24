from Autokolcsonzo import Autokolcsonzo
from Szemelyauto import Szemelyauto
from Teherauto import Teherauto

class BookingSystem:

    def __init__(self):
        self._kolcsonzo = Autokolcsonzo("Happy Car")
        self.init_data()

    def init_data(self):
        self._kolcsonzo.autok = Szemelyauto("AAA-101", "Személyautó", 20000)
        self._kolcsonzo.autok = Szemelyauto("AAA-102", "Személyautó", 20000)
        self._kolcsonzo.autok = Teherauto("BBB-101", "Teherautó", 30000)

        self._kolcsonzo.foglalas_rendszam("AAA-102", "Hétfő")
        self._kolcsonzo.foglalas_rendszam("AAA-102", "Kedd")
        self._kolcsonzo.foglalas_rendszam("BBB-101", "Szerda")
        self._kolcsonzo.foglalas_rendszam("BBB-101", "Csütörtök")


    def user_interact(self):
        while True:
            print("1. Autók listázása")
            print("2. Autók foglalása")
            print("3. Autó foglalás lemondása")
            print("4. Bérlések listázása")
            print("5. Kilépés")

            menu = input("Válassza a fenti menüpontból: ")

            if menu == "1":
                self._kolcsonzo.autok
            elif menu == "2":
                rendszam = input("Add meg a rendszámot: ").upper()
                nap = input("Add meg a bérlés napját (pl. Hétfő): ")
                ar = self._kolcsonzo.foglalas_rendszam(rendszam, nap)
                if ar:
                    print(f"A bérlés sikeres! Az ára: {ar} Ft")
            elif menu == "3":
                rendszam = input("Add meg a rendszámot: ").upper()
                nap = input("Add meg a lemondani kívánt napot: ")
                self._kolcsonzo.lemondas_rendszam(rendszam, nap)
            elif menu == "4":
                print("Aktuális bérlések:")
                for b in self._kolcsonzo.berlesek:
                    print(f" - {b.nap}: {b.auto.rendszam}")
            elif menu == "5":
                break


booking_system = BookingSystem()
booking_system.user_interact()