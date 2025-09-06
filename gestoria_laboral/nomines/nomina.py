class Nomina:
    def __init__(self, empleat, mes, any, import_brut):
        self.empleat = empleat
        self.mes = mes
        self.any = any
        self.import_brut = import_brut

    def __str__(self):
        return f"Nòmina de {self.empleat.nom} - {self.mes}/{self.any}: {self.import_brut}€"
