#Stwórz klasę Uzytkownik z atrybutem _wiek. Użyj dekoratora @property, aby stworzyć
#właściwość wiek. Getter powinien zwracać wiek, a setter powinien sprawdzać, czy podany
#wiek jest w zakresie od 0 do 120. Jeśli nie jest, powinien wyświetlić komunikat błędu i nie
#zmieniać wartości

class User:
    def __init__(self, name, age):
        self.name = name
        self._age = 0
        self.age = age

    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, new_age):
        if 0 <= new_age <= 120:
            self._age = new_age
        else:
            print("Błąd: Wiek musi być w zakresie od 0 do 120!")

user1 = User("Anna", 145)

print(user1.age)
