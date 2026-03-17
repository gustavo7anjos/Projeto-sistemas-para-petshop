
# Este módulo é responsável por gerenciar
# os clientes do petshop.

# Dicionário que armazena todos os clientes
clientes = {}


# Função para cadastrar cliente
def cadastrar_cliente():

    print("\n--- Cadastro de Cliente ---")

    cpf = input("CPF: ")

    # Verifica se o CPF já existe
    if cpf in clientes:
        print("CPF já cadastrado!")
        return

    nome = input("Nome completo: ")
    telefone = input("Telefone: ")
    email = input("Email: ")

    # Endereço do cliente
    rua = input("Rua: ")
    numero = input("Número: ")
    bairro = input("Bairro: ")
    cidade = input("Cidade: ")
    estado = input("Estado: ")

    # Criação do cliente dentro do dicionário
    clientes[cpf] = {
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "endereco": (rua, numero, bairro, cidade, estado),
        "total_gasto": 0
    }

    print("Cliente cadastrado com sucesso!")


# Função para atualizar dados do cliente
def atualizar_cliente():

    print("\n--- Atualizar Cliente ---")

    cpf = input("CPF: ")

    # Verifica se o cliente existe
    if cpf not in clientes:
        print("Cliente não encontrado!")
        return

    telefone = input("Novo telefone: ")
    email = input("Novo email: ")

    # Atualiza apenas se o usuário digitou algo
    if telefone:
        clientes[cpf]["telefone"] = telefone

    if email:
        clientes[cpf]["email"] = email

    print("Dados atualizados!")


# Função para remover cliente
def remover_cliente(pets):

    print("\n--- Remover Cliente ---")

    cpf = input("CPF: ")

    # Verifica se o cliente existe
    if cpf not in clientes:
        print("Cliente não encontrado!")
        return

    # Remove cliente
    del clientes[cpf]

    # Remove todos os pets do cliente
    pets[:] = [pet for pet in pets if pet["cpf_dono"] != cpf]

    print("Cliente e seus pets foram removidos.")