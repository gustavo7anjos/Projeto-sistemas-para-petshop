# Esse módulo cuida da parte de serviços
# Aqui registra os serviços feitos e mostra alguns relatórios

# Lista onde ficam todos os serviços realizados
servicos_realizados = []

# Serviços disponíveis no sistema 
servicos_disponiveis = {
    1: {'nome': 'Banho', 'preco': 80},
    2: {'nome': 'Tosa', 'preco': 100},
    3: {'nome': 'Consulta', 'preco': 120},
    4: {'nome': 'Hospedagem', 'preco': 150}
}


# Função para registrar um serviço para um pet
def registrar_servico(clientes, pets):

    print("\n--- Registrar Serviço ---")

    # Pede o CPF do cliente
    cpf = input("CPF do cliente: ")

    # Verifica se o cliente existe
    if cpf not in clientes:
        print("Cliente não encontrado!")
        return

    # Pede o nome do pet
    nome_pet = input("Nome do pet: ")

    pet_encontrado = None

    # Procura o pet na lista
    for pet in pets:
        if pet["nome"] == nome_pet and pet["cpf_dono"] == cpf:
            pet_encontrado = pet
            break

    # Se não encontrou o pet, encerra
    if pet_encontrado is None:
        print("Pet não encontrado!")
        return

    print("\nServiços disponíveis:")

    # Mostra os serviços disponíveis com código e preço
    for codigo, servico in servicos_disponiveis.items():
        print(f"{codigo} - {servico['nome']} (R$ {servico['preco']})")

    # Tenta converter a opção para número
    try:
        opcao = int(input("Escolha o serviço: "))
    except ValueError:
        print("Entrada inválida!")
        return

    # Verifica se a opção escolhida existe
    if opcao not in servicos_disponiveis:
        print("Serviço inválido!")
        return

    servico = servicos_disponiveis[opcao]

    # Registra o serviço na lista
    servicos_realizados.append({
        "cpf": cpf,
        "pet": nome_pet,
        "servico": servico["nome"],
        "preco": servico["preco"]
    })

    # Atualiza o total gasto do cliente
    clientes[cpf]["total_gasto"] += servico["preco"]

    # Atualiza a quantidade de serviços do pet
    pet_encontrado["total_servicos"] += 1

    print("Serviço registrado com sucesso!")


# Função para gerar relatórios do sistema
def relatorios(clientes, pets):

    print("\n===== RELATÓRIOS =====")

    # Quantidades gerais
    total_clientes = len(clientes)
    total_pets = len(pets)
    total_servicos = len(servicos_realizados)

    # Soma total do faturamento
    faturamento = sum(servico["preco"] for servico in servicos_realizados)

    # Exibe os dados básicos
    print(f"Total de clientes: {total_clientes}")
    print(f"Total de pets: {total_pets}")
    print(f"Total de serviços realizados: {total_servicos}")
    print(f"Faturamento total: R$ {faturamento}")

    # Verifica qual cliente mais gastou
    if clientes:
        cliente_top = max(clientes.items(), key=lambda x: x[1]["total_gasto"])
        print(f"Cliente que mais gastou: {cliente_top[1]['nome']}")

    # Calcula o ticket médio (valor médio por serviço)
    if total_servicos > 0:
        ticket_medio = faturamento / total_servicos
        print(f"Ticket médio: R$ {ticket_medio:.2f}")