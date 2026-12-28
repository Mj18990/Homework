#Napisz program, który próbuje otworzyć i odczytać plik o nazwie nieistniejacy.txt. Użyj bloku
#try...except, aby obsłużyć wyjątek FileNotFoundError i wyświetlić przyjazny komunikat
#użytkownikowi


try:
    with open("nieistniejacy.txt", "r", encoding="utf-8") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("Błąd: Nie znaleziono pliku nieistniejacy.txt!")