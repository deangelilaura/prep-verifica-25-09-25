class ContoCorrente:
    def __init__(self, titolare, numeroConto):
        self.__titolare = titolare
        self.__numeroConto = numeroConto
        self.__saldo = 0.0

    def versa(self, importo):
        if importo > 0:
            self.__saldo += importo
        else:
            print("Importo versato deve essere positivo.")

    def preleva(self, importo):
        if importo <= 0:
            print("Importo prelevato deve essere positivo.")
            return False
        if importo > self.__saldo:
            print("Saldo insufficiente.")
            return False
        self.__saldo -= importo
        return True

    def getSaldo(self):
        return self.__saldo

    def stampaEstrattoConto(self):
        print(f"Titolare: {self.__titolare}")
        print(f"Numero Conto: {self.__numeroConto}")
        print(f"Saldo: €{self.__saldo:.2f}")
        print("-" * 30)


# Programma principale per testare la classe
def main():
    conto1 = ContoCorrente("Mario Rossi", "IT1234567890")
    conto2 = ContoCorrente("Luca Bianchi", "IT0987654321")

    # Operazioni su conto1
    conto1.versa(1000)
    conto1.preleva(250)
    conto1.preleva(900)  # dovrebbe fallire, saldo insufficiente

    # Operazioni su conto2
    conto2.versa(500)
    conto2.preleva(100)
    conto2.versa(-50)    # dovrebbe dare errore importo negativo

    # Stampa estratti conto
    conto1.stampaEstrattoConto()
    conto2.stampaEstrattoConto()


if __name__ == "__main__":
    main()
