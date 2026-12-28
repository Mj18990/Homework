# Stwórz klasę KalkulatorWalut. Dodaj w niej metodę statyczną (@staticmethod) o nazwie
# usd_na_pln, która przyjmuje kwotę w dolarach i zwraca ją przeliczoną na złotówki (przyjmij
# stały kurs, np. 1 USD = 4.0 PLN). Wywołaj tę metodę bez tworzenia obiektu klasy.


class CurrencyCalc:
    @staticmethod
    def usd_to_pln(amount):
        return amount * 4.0


calculator = CurrencyCalc()

print(calculator.usd_to_pln(100))

print(CurrencyCalc.usd_to_pln(100))