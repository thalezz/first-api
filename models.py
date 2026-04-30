from pydantic import BaseModel

class Usuario(BaseModel):
    id: int
    nome: str
    email: str
    idade: int

banco_de_dados = [
    {"id": 1, "nome": "João", "email": "joao@email.com", "idade": 30},
    {"id": 2, "nome": "Maria", "email": "maria@email.com", "idade": 25}
]