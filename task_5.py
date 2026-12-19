#Stwórz klasę bazową Figura z metodą oblicz_pole(), która pass (nic nie robi). Następnie
#stwórz dwie klasy potomne: Kwadrat (z atrybutem bok) i Kolo (z atrybutem promien). W obu
#klasach nadpisz metodę oblicz_pole() odpowiednimi wzorami matematycznymi (dla koła
#przyjmij PI=3.14159). Stwórz listę zawierającą jeden kwadrat i jedno koło, a następnie w
#pętli wydrukuj pole każdej figury

class Figure:
    def calculate_area(self):
        pass

class Square(Figure):
    def __init__(self, side):
        self.side = side

    def calculate_area(self):
        return self.side * self.side

class Circle(Figure):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return 3.14159 * self.radius**2

square_1 = Square(5)
circle_1 = Circle(9)

figures = [square_1, circle_1]

for figure in figures:
    print(figure.calculate_area())
    