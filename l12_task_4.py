#Napisz funkcję bezpieczne_dzielenie(a, b), która zwraca wynik dzielenia a / b. Użyj bloku
#try...except, aby obsłużyć błąd ZeroDivisionError. Jeśli wystąpi ten błąd, funkcja powinna
#zwrócić None i wyświetlić komunikat "Błąd: Dzielenie przez zero!".

 
def safe_division(a, b):
    try:
        result = a /b
        return result

    except ZeroDivisionError: 
        print("Błąd: Dzielenie przez zero!")
        return None
        

a = 15
b = 3

print(safe_division(a, b))