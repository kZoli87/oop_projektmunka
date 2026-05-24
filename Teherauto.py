from Auto import Auto

class Teherauto(Auto):
        def __init__(self, rendszam, tipus, berleti_dij):
            super().__init__(rendszam, tipus, berleti_dij)
            self._teherbiras = ["1_tonna", "2_tonna"]

        @property
        def rendszam(self):
            return self._rendszam

        @property
        def tipus(self):
            return self._tipus

        @property
        def berleti_dij(self):
            return self._berleti_dij

        @property
        def berelve(self):
            return self._berelve

        def berles(self):
            if not self._berelve:
                self._berelve = True
            else:
                print("Sajnos az autó már foglalt")

        def lemondas(self):
            if self._berelve:
                self._berelve = False
            else:
                print("Hiba! Az autó nem volt foglalt")