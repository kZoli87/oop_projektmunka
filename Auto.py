from abc import ABC, abstractmethod

class Auto(ABC):
    def __init__(self, rendszam, tipus, berleti_dij):
        self._rendszam = rendszam
        self._tipus = tipus
        self._berleti_dij = berleti_dij
        self._berelve = False


    @abstractmethod
    def berles(self):
        pass

    @abstractmethod
    def lemondas(self):
        pass