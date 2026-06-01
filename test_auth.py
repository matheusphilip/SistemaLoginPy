from auth import cadastrar, login

def test_cadastro_valido():
    assert cadastrar("Anakin", "1234") == True

def test_senha_curta():
    assert cadastrar("Anakin", "12") == False

def test_login_valido():
    assert login("Anakin", "1234") == True

def test_login_invalido():
    assert login("Luke", "1234") == False

def test_usuario_duplicado():
    cadastrar("Anakin", "1234")

    assert cadastrar("Anakin", "1234") == False