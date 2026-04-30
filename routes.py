from fastapi import FastAPI
from models import banco_de_dados, Usuario

app = FastAPI()

@app.get("/usuarios") 
def listar_usuarios():
    return banco_de_dados

@app.get("/usuarios/{usuario_id}")
def obter_usuario(usuario_id: int):
    for usuario in banco_de_dados:
        if usuario["id"] == usuario_id:
            return usuario
    return {"error": "Usuário não encontrado"}

@app.post("/usuarios")
def criar_usuario(usuario: Usuario):
    novo_usuario = usuario.dict()
    banco_de_dados.append(novo_usuario)
    return novo_usuario

@app.put("/usuarios/{usuario_id}")
def atualizar_usuario(usuario_id: int, usuario: Usuario):   
    for i, u in enumerate(banco_de_dados):
        if u["id"] == usuario_id:
            banco_de_dados[i] = usuario.dict()
            return banco_de_dados[i]
    return {"error": "Usuário não encontrado"}

@app.delete("/usuarios/{usuario_id}")  
def deletar_usuario(usuario_id: int):
    for i, u in enumerate(banco_de_dados):
        if u["id"] == usuario_id:
            del banco_de_dados[i]
            return {"message": "Usuário deletado"}
    return {"error": "Usuário não encontrado"}
