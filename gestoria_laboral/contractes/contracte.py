class Contracte:
    def __init__(self, empleat, tipus, data_inici, data_fi=None):
        self.empleat = empleat
        self.tipus = tipus
        self.data_inici = data_inici
        self.data_fi = data_fi

    def __str__(self):
        return f"Contracte {self.tipus} per {self.empleat.nom} des de {self.data_inici}"
