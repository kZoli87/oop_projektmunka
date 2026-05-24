from Berles import Berles

class Autokolcsonzo:
    def __init__(self, nev):
        self._nev = nev
        self._autok = []
        self._berlesek = []

    @property
    def nev(self):
        return self._nev

    @property
    def autok(self):
        for auto in self._autok:
            print(f"Autó rendszáma: {auto.rendszam}, Típusa: {auto.tipus}, Bérleti díja: {auto._berleti_dij}, Bérbe adva? {auto.berelve}")

    @autok.setter
    def autok(self, new_autok):
        self._autok.append(new_autok)

    @property
    def berlesek(self):
        return self._berlesek

    def foglalas_rendszam(self, rendszam, nap):
        for auto in self._autok:
            if auto.rendszam == rendszam:
                for b in self._berlesek:
                    if b.auto.rendszam == rendszam and b.nap == nap:
                        print(f"Sajnos az autó erre a napra ({nap}) már foglalt.")
                        return None
                self._berlesek.append(Berles(auto, nap))
                if not auto.berelve:
                    auto.berles()
                return auto.berleti_dij

    def lemondas_rendszam(self, rendszam, nap):
        for auto in self._autok:
            if auto.rendszam == rendszam:
                siker = False
                for b in self._berlesek:
                    if b.auto.rendszam == rendszam and b.nap == nap:
                        self._berlesek.remove(b)
                        siker = True
                        break

                if siker:
                    van_meg_berles = False
                    for b in self._berlesek:
                        if b.auto.rendszam == rendszam:
                            van_meg_berles = True
                            break
                    if not van_meg_berles:
                        auto.lemondas()
                    print("Bérlés sikeresen lemondva.")
                    return
                else:
                    print("Erre a napra nincs bérlés rögzítve ehhez az autóhoz.")
                    return
            print("Nincs ilyen autó.")
