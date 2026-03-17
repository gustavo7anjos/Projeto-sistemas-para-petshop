# Esse módulo cuida da parte de pets
# Aqui dá pra cadastrar e também listar os pets

# Lista que guarda todos os pets cadastrados
pets = []


# Função para cadastrar um novo pet
def cadastrar_pet(clientes):

    print("\n--- Cadastro de Pet ---")

    # Pede o CPF do dono do pet
    cpf = input("CPF do dono: ")

    # Verifica se o CPF existe na lista de clientes
    if cpf not in clientes:
        print("CPF não encontrado!")
        return  # sai da função se não encontrar

    # Pede os dados do pet
    nome = input("Nome do pet: ")
    especie = input("Espécie: ")

    # Cria um dicionário com as informações do pet
    pet = {
        "nome": nome,
        "especie": especie,
        "cpf_dono": cpf,
        "total_servicos": 0  # começa com 0 serviços
    }

    # Adiciona o pet na lista geral
    pets.append(pet)

    print("Pet cadastrado com sucesso!")


# Função para listar pets a partir do CPF do dono
def listar_pets_por_cpf():

    print("\n--- Listar Pets ---")

    # Pede o CPF do cliente
    cpf = input("CPF do dono: ")

    # Filtra os pets que pertencem a esse CPF
    encontrados = [pet for pet in pets if pet["cpf_dono"] == cpf]

    # Verifica se encontrou algum pet
    if not encontrados:
        print("Nenhum pet encontrado.")
    else:
        # Mostra os dados de cada pet encontrado
        for pet in encontrados:
            print(f"Nome: {pet['nome']} | Espécie: {pet['especie']} | Serviços: {pet['total_servicos']}")