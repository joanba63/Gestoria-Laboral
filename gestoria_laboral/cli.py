import sys
from empleats.empleat import Empleat
from contractes.contracte import Contracte
from nomines.nomina import Nomina
from informes.informe import Informe

def main():
    print("Gestoria Laboral - CLI")
    print("1. Llistar empleats")
    print("2. Llistar contractes")
    print("3. Llistar nòmines")
    print("4. Generar informe")
    print("0. Sortir")
    opcio = input("Escull una opció: ")
    if opcio == "0":
        sys.exit(0)
    else:
        print("Funcionalitat pendent d'implementar.")

if __name__ == "__main__":
    main()
