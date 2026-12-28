#Stwórz klasę Punkt do reprezentowania punktu w 2D, z atrybutami x i y. Zaimplementuj
#metodę str, aby print(punkt) wyświetlał współrzędne w formacie (x, y)


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"


point_1 = Point(3, 5)

print(point_1)