import hashlib

usuarios = []

def cadastrar(usuario, senha):
    if usuario == "":
        return False
    if senha == "":
        return False
    if len(senha) < 4:
        return False
    for u in usuarios:
        if u["usuario"] == usuario:
            return False
    
    novo_usuario = {
        "usuario": usuario,
        "senha": criptografar(senha)
    }

    usuarios.append(novo_usuario)

    return True

def login(usuario, senha):
    for u in usuarios:
        if u["usuario"] == usuario and u["senha"] == criptografar(senha):
            return True
    
    return False

def criptografar(senha):
    return hashlib.sha256(senha.encode()).hexdigest()