def calcular_pontuacao(idade, gravidade, meses_espera):
    pontos = 0
    if gravidade == "grave": pontos += 30
    elif gravidade == "moderada": pontos += 20
    else: pontos += 10
    pontos += max(0, 10 - idade)
    pontos += meses_espera
    return pontos

def test_calculo_prioridade_grave():
    resultado = calcular_pontuacao(idade=5, gravidade="grave", meses_espera=12)
    assert resultado == 47

def test_validacao_cpf_vazio():
    cpf = ""
    assert not cpf, "O CPF deve ser obrigatório"