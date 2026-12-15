# Lista de tarefa 
#   1 - Mostrar todas as tarefas
#   2 - Mostrar tarefas concluídas
#   3 - Mostrar tarefas pendentes
#   4 - Mostrar tarefas por prioridade
#   5 - Cadastrar tarefa nova
#   6 - Finalizar tarefa
#   7 - remover tarefa
#   8 - Sair
Lista_tarefas = [
    {"tarefa":"estudar", "Concluida":"nao", "prioridade":"media"},
    {"tarefa":"trabalhar", "Concluida":"nao", "prioridade":"alta"},
    {"tarefa":"meditar", "Concluida":"nao", "prioridade":"baixa"},
    {"tarefa":"caminhar", "Concluida":"nao", "prioridade":"baixa"}
]

def todas():
    for tarefas in Lista_tarefas:
            print(tarefas)

def concluidas():
    for finalizado in Lista_tarefas:
        if finalizado["Concluida"] == "sim":
            print(finalizado["tarefa"])

def pendentes():
    for pendente in Lista_tarefas:
        if pendente["Concluida"] == "nao":
            print(pendente["tarefa"])

def priopridades():
    for prioridade in Lista_tarefas:
        if prioridade["prioridade"] == "alta":
            print(prioridade["tarefa"])

def NovaTarefa():
    tarefa = input("Digite a nova tarefa: ")
    concluida = "nao"
    prioridade = input("Digite a prioridade da tarefa: ")

    novatarefa = {
        "tarefa":tarefa,
        "Concluida":concluida,
        "prioridade":prioridade
    }
    Lista_tarefas.append(novatarefa)
    print(Lista_tarefas)
    print("Tarefa adicionada!! ")

def Concluir_Tarefa():
    tarefa = input("Digite a tarefa que deseja marcar como concluida: ")
    for concluir in Lista_tarefas:
        if concluir["tarefa"] == tarefa:
            concluir["Concluida"] = "sim"
            print (concluir)
            
def Remover():
    removendo = input("Digite a tarefa que deseja remover: ")
    for tarefa in Lista_tarefas:
        if tarefa["tarefa"] == removendo:
            Lista_tarefas.remove (tarefa)

while True:

    print("")
    print("1 - Mostrar todas as tarefas: ")
    print("2 - Mostrar tarefas concluídas: ")
    print("3 - Mostrar tarefas pendentes: ")
    print("4 - Mostrar tarefas com prioridade: ")
    print("5 - Mostrar tarefa nova: ")
    print("6 - Finalizar tarefa: ")
    print("7 - Remover tarefa: ")
    print("8 - Sair: ")
    print("")

    menu = input("Digite uma das opções: ")
    print("")

    if menu == "1":
        todas()
        
    elif menu == "2":
        concluidas()

    elif menu == "3":
        pendentes()

    elif menu == "4":
        priopridades()

    elif menu == "5":
        NovaTarefa()

    elif menu == "6":
        Concluir_Tarefa()

    elif menu == "7":
        Remover()

    elif menu == "8":
        print("Desligando...")
        break

    else:
        print("Opção Invalida!! ")
        print("")