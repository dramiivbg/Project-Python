
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        print(f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años.")


persona1 = Persona("Juan", 30)
persona1.saludar()  # Hola, mi nombre es Juan y tengo 30 años.


def describir_persona(persona):
    print(f"{persona.nombre} tiene {persona.edad} años.")

describir_persona(persona1)  # Juan tiene 30 años.

def mostrar_informacion_de(**kwargs):
    for clave, valor in kwargs.items():
        print(f"{clave}: {valor}")

mostrar_informacion_de(nombre="Ana", edad=25, ciudad="Madrid")

mostrar_informacion_de(nombre="Elian", edad=20)



def equilibrio(text: str) -> bool:
    text = text.upper()

    return  text.count('J') == text.count('R')


equilibrio1 = equilibrio("jJRJrR")
print(equilibrio1)  # True

equilibrio2 = equilibrio("jjr")
print(equilibrio2)  # False


def sumaHuevosDinosaurios(lista: list[int]) -> int:
    return sum(num for num in lista if num % 2 == 0)

suma1 = sumaHuevosDinosaurios([1, 2, 3, 4, 5, 6])
print(suma1)  # 12


def sumGoal(lista: list[int], goal: int):
    index_initial = 0;
    index = 1;
    num = lista[index_initial];
    sum = 0;

    while index_initial < len(lista) - 1:
        sum = num + lista[index];
        if sum == goal:
            return [index_initial, index];
        index += 1;
        if index == len(lista):
            index_initial += 1;
            index = index_initial + 1;
            num = lista[index_initial];
            sum = 0;
    
    return None;

sumGoal1 = sumGoal([1, 2, 3, 4, 5], 5)
print(sumGoal1)  # [3, 4]
    
    
