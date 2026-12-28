#Stwórz klasę Film, która przy tworzeniu obiektu będzie przyjmować tytul, rezyser i
#rok_produkcji. Dodaj metodę informacje(), która będzie zwracać string z pełnymi
#informacjami o filmie w formacie: "Tytuł" (rok_produkcji), reżyseria: Reżyser. Stwórz dwa
#obiekty tej klasy i wydrukuj informacje o nich.
#(proste)

class Film:
    def __init__(self, title, director, year_of_publishing):
        self.title = title
        self.director = director
        self.year_of_publishing = year_of_publishing

    def information(self):
        return f'"{self.title}", {self.year_of_publishing}, reżyseria: {self.director}'

film_1 = Film("Lord of the Rings", "Peter Jackson", 2001)
film_2 = Film("Infinity War", "Russo Brothers", 2018)

print(film_1.information())
print(film_2.information())