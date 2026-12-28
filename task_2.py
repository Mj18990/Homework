#Zdefiniuj klasę Produkt z konstruktorem init przyjmującym nazwa, cena i kategoria. Stwórz
#obiekt tej klasy, a następnie wydrukuj każdy z jego atrybutów w osobnej linii

class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

product_1 = Product("milk", 3.50, "dairy")

print(product_1.name)
print(product_1.price)
print(product_1.category)
