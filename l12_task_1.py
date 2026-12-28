#Stwórz klasę danych (@dataclass) o nazwie Film, która będzie przechowywać tytuł (string),
#reżysera (string) i rok_produkcji (integer). Utwórz dwie instancje tej klasy i wyświetl je



from dataclasses import dataclass

@dataclass
class FILM:
    title: str
    director: str
    year_of_publishing: int

film_1 = FILM("Lord of the Rings", "Peter Jackson", 2001)
film_2 = FILM("Barbie", "Greta Gerwig", 2023)

print(film_1)
print(film_2)

       