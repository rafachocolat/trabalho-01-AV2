def autenticar_usuario(usuario, senha, usuarios_db):
    if usuarios_db.get(usuario) == senha:
        return True
    return False


usuarios = {
    "admin": "1234",
    "joao": "senha123",
    "maria": "abc@2024"
}

usuario_digitado = input("Usuário: ")
senha_digitada = input("Senha: ")

if autenticar_usuario(usuario_digitado, senha_digitada, usuarios):
    print("Autenticação bem-sucedida!")
else:
    print("Usuário ou senha incorretos.")