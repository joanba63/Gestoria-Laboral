class Empleat:
    def __init__(self, nom, dni, categoria):
        self.nom = nom
        self.dni = dni
        self.categoria = categoria

    def __str__(self):
        return f"{self.nom} ({self.dni}) - {self.categoria}"
