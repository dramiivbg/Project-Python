from datetime import date
from pydantic import BaseModel, EmailStr, Field, field_validator, ValidationError


class Direccion(BaseModel):
    ciudad: str
    pais: str = "Colombia"  # valor por defecto


class Usuario(BaseModel):
    id: int
    nombre: str = Field(min_length=2, max_length=50)
    edad: int = Field(ge=0, le=120)          # entre 0 y 120
    email: str
    fecha_registro: date
    activo: bool = True
    direccion: Direccion | None = None

    @field_validator("email")
    @classmethod
    def validar_email(cls, v: str) -> str:
        if "@" not in v:
            raise ValueError("El email debe contener '@'")
        return v.lower()


# 1) Datos válidos (nota que algunos vienen como string y se convierten)
datos = {
    "id": "1",                      # str -> int
    "nombre": "Ana Gómez",
    "edad": "28",                   # str -> int
    "email": "ANA@Ejemplo.com",
    "fecha_registro": "2025-03-15", # str -> date
    "direccion": {"ciudad": "Cali"},
}

usuario = Usuario(**datos)
print(usuario)
print(usuario.id, type(usuario.id))          # 1 <class 'int'>
print(usuario.email)                          # ana@ejemplo.com
print(usuario.direccion.pais)                 # Colombia

# 2) Serialización
print(usuario.model_dump())                   # a diccionario
print(usuario.model_dump_json(indent=2))      # a JSON

# 3) Datos inválidos
datos_malos = {
    "id": "abc",
    "nombre": "A",
    "edad": 200,
    "email": "sin-arroba",
    "fecha_registro": "no-es-fecha",
}

try:
    Usuario(**datos_malos)
except ValidationError as e:
    print(e)