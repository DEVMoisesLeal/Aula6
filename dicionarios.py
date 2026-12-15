# Não é uma atividade para entregar no github


clientes = [
    {"nome":"Ana", "cel":"222222", "empresa":"FIAT"},
    {"nome":"Pedro", "cel":"888888", "empresa":"INTEL"},
    {"nome":"Maria", "cel":"777777", "empresa":"SEBRAE"},
    {"nome":"Felipe", "cel":"555555", "empresa":"INTEL"}
]

empresa_digitada = input ("Digite a empresa: ")
for cliente in clientes:
    if cliente["empresa"] == empresa_digitada:
        print (cliente)

nome = input("Digite o nome do Cliente: ")
cel = input("Digite o celular do Cliente: ")
empresa = input("Digite a empresa do Cliente: ")

novo_cliente = {
    "nome": nome,
    "cel": cel,
    "empresa": empresa
}

clientes.append(novo_cliente)
print (clientes)

nome_cliente = input("Digite o nome do cliente para remover: ")
for cliente in clientes:
    if cliente["nome"] == nome_cliente:
        clientes.remove (cliente)
        break

print(clientes)