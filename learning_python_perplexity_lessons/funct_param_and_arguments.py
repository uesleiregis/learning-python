
def saudacao(nome, sobrenome = "Silva", formal = True):
    """
        nome: parametro posicional obrigatório
        sobrenome: parâmetro DEFAULT
        formal: parâmetro keyword com default
    """
    if formal:
        return f"Prezado(a) {nome} {sobrenome}"
    else:
        return f"É isso aí {nome}!"

print(saudacao("Uéslei")) #Prezado(a) Uéslei Silva
print(saudacao("Maria", "Medeiros"))
print(saudacao("Maria", "Medeiros", False))
