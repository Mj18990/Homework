#Stwórz klasę bazową Pracownik z atrybutami imie i stawka_godzinowa. Dodaj metodę
#oblicz_pensje(liczba_godzin). Następnie stwórz klasę potomną Programista, która
#dziedziczy po Pracownik. W klasie Programista dodaj atrybut jezyki_programowania (lista
#stringów). Stwórz obiekt klasy Programista i wywołaj na nim metodę oblicz_pensje.

class Workers:
    def __init__(self, name, hour_wage):
        self.name = name
        self.hour_wage = hour_wage

    def calculate_salary(self, hours):
        return hours * self.hour_wage

class Developers(Workers):
    def __init__(self, name, hour_wage, programming_languages):
        super().__init__(name, hour_wage)
        self.programming_languages = programming_languages

developer_1 = Developers("Anna", 70, ["Python", "Java"])

print(developer_1.calculate_salary(180))
