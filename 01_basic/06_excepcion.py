
def dividir(a: int, b: int):
    try:
        return a / b
    except ZeroDivisionError:
        print("No se puede dividir entre cero")
        return None
    except TypeError:
        print("Los argumentos deben ser números")
        return None
    finally:
        print("Operación finalizada")


division1 = dividir(10, 2)
print(division1)  # 5.0