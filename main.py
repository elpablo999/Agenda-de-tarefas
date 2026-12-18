import json
from datetime import datetime


# 1. Carregar tarefas
def carregar_tarefas():
    try:
        with open("tarefas.json", "r", encoding="utf-8") as dados:
            tarefas = json.load(dados)
            return tarefas

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []


tarefas = carregar_tarefas()


# 2. Salvar tarefas
def salvar_tarefas(tarefas):
    with open("tarefas.json", "w", encoding="utf-8") as dados:
        json.dump(tarefas, dados, indent=4, ensure_ascii=False)


# 3. Remover tarefas sem nome
tarefas = [
    tarefa for tarefa in tarefas
    if tarefa.get("nome", "").strip()
]

salvar_tarefas(tarefas)


# 4. Cadastrar tarefa
def cadastrar_tarefa(tarefas):
    nome = input("Digite o nome da tarefa: ").strip()

    if not nome:
        print("O nome da tarefa não pode ficar vazio.")
        return

    tarefa = {
        "nome": nome,
        "status": "pendente",
        "data_conclusao": None
    }

    tarefas.append(tarefa)
    salvar_tarefas(tarefas)

    print("Tarefa cadastrada com sucesso!")


# 5. Listar tarefas
def listar_tarefas():
    if not tarefas:
        print("Sem tarefas cadastradas.")
        return

    for indice, valor in enumerate(tarefas, start=1):

        if valor["status"] == "concluida":
            status = "concluida 👍"
        else:
            status = "⏳️ pendente"

        print(f"\nTarefa {indice}")
        print(f"Nome: {valor['nome']}")
        print(f"Status: {status}")

        if valor["status"] == "concluida":
            print(f"Data de conclusão: {valor.get('data_conclusao', 'Não registrada')}")

        print("-" * 30)


# 6. Concluir tarefa
def concluir_tarefa():
    if not tarefas:
        print("Sem tarefas cadastradas.")
        return

    for indice, valor in enumerate(tarefas, start=1):
        print(indice, valor["nome"], valor["status"])

    try:
        numero = int(input("Digite o número da tarefa que deseja concluir: "))

    except ValueError:
        print("Digite apenas números.")
        return

    if numero < 1 or numero > len(tarefas):
        print("Número inválido!")
        return

    tarefa = tarefas[numero - 1]

    if tarefa["status"] == "concluida":
        print("Essa tarefa já foi concluída!")
        return

    tarefa["status"] = "concluida"
    tarefa["data_conclusao"] = datetime.now().strftime("%d/%m/%Y")

    salvar_tarefas(tarefas)

    print("Tarefa concluída com sucesso!")


# 7. Excluir tarefa
def excluir_tarefa():
    if not tarefas:
        print("Sem tarefas cadastradas.")
        return

    for indice, valor in enumerate(tarefas, start=1):
        print(indice, valor["nome"], valor["status"])

    try:
        numero = int(input("Digite o número da tarefa que deseja excluir: "))

    except ValueError:
        print("Digite apenas números.")
        return

    if numero < 1 or numero > len(tarefas):
        print("Número inválido!")
        return

    tarefas.pop(numero - 1)
    salvar_tarefas(tarefas)

    print("Tarefa excluída com sucesso!")


# 8. Menu principal
def menu():
    while True:
        print("\n===== AGENDA DE TAREFAS =====")
        print("1 - Cadastrar tarefa")
        print("2 - Listar tarefas")
        print("3 - Concluir tarefa")
        print("4 - Excluir tarefa")
        print("5 - Sair")

        opcao = input("Digite uma opção: ").strip()

        if opcao == "1":
            cadastrar_tarefa(tarefas)

        elif opcao == "2":
            listar_tarefas()

        elif opcao == "3":
            concluir_tarefa()

        elif opcao == "4":
            excluir_tarefa()

        elif opcao == "5":
            print("Agenda encerrada!")
            break

        else:
            print("Opção inválida!")


# 9. Executar programa
menu()
    
