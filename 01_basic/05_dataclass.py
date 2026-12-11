from dataclasses import dataclass;

@dataclass
class Person:
    name: str;
    age: int;

    def __post_init__(self):
        if not isinstance(self.name, str):
            raise TypeError("El nombre debe ser una cadena de texto.");
        if not isinstance(self.age, int):
            raise TypeError("La edad debe ser un número entero.");

if __name__ == "__main__":
    person1 = Person("Juan", 30);
    print(person1.name)  # Juan
    print(person1.age)   # 30