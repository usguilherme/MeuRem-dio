medicamentos = []

def menu():
    print("--- LEMBRETE DE MEDICAMENTOS --- \n")
    print("1 - Adicionar um medicamento")
    print("2 - Listar Medicamentos")
    print("3 - Marcar medicamento como tomado")
    print("0 - Sair")
    return input("Escolha uma opção: ").strip()

def adicionar_medicamento():
    nome = input("Digite o nome do medicamento: ").strip()
    horario = input("Digite o horário para tomar o medicamento ex(12:00) ").strip()
    medicamento = {"nome" : nome, "horario" : horario, "tomado" : False } #Chave e valor, Dicionário, um único remédio
    medicamentos.append(medicamento) #Uma lista, pode ter vários remédios
    print(f"✅ Medicamento '{nome}' adicionado com sucesso!\n")


def listar_elementos():
    if len(medicamentos) == 0:
        print("⚠️ Nenhum medicamento cadastrado!\n")
        return

    for chave in medicamentos:
        if chave["tomado"]:
            status = "✔ Tomado"
        else:
            status = "❌ Pendente"

        print(chave["nome"] + " - " + chave["horario"] + " - " + status)


def marcar_tomado():
    nome = input("Digite o nome do medicamento que já foi tomado: ").strip()
    achou = False

    for i in medicamentos:
        if i["nome"].lower() == nome.lower(): #Achei o remédio no array
            i["tomado"] = True
            achou = True
            break

    if achou:
        print(f"✅ Medicamento '{nome}' marcado como tomado!\n")
    else:
        print(f"⚠️ Medicamento '{nome}' não encontrado!\n")

def saindo_programa():
    print("Saindo do programa...")
    exit() #sair de todo o algoritmo

from datetime import datetime

def checar_lembretes():
    agora = datetime.now().strftime("%H:%M")
    lembretes = []

    for med in medicamentos:
        if med["horario"] == agora and not med["tomado"]:
            lembretes.append(med["nome"])

    if lembretes:
        print("\n⏰ Lembrete! É hora de tomar:")
        for nome in lembretes:
            print(f"- {nome}")
        print()

while True:
    checar_lembretes()
    opcao = menu()

    if opcao == "1":
        print("Você  escolheu adicionar o medicamento!")
        adicionar_medicamento()
    elif opcao == "2":
        print("Você  escolheu listar os medicamentos!")
        listar_elementos()
    elif opcao == "3":
        marcar_tomado()
        print("Você  escolheu marcar o medicamento como tomado!")
    elif opcao == "0":
        saindo_programa()
    else:
        print("Opção inválida! Tente novamente.")


