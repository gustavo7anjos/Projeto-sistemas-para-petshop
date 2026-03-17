# Esse arquivo é o principal do sistema
# Ele mostra o menu e chama as funções dos outros módulos

# Importando listas e funções que vão ser usadas
from clientes import clientes, cadastrar_cliente, atualizar_cliente, remover_cliente
from pets import pets, cadastrar_pet, listar_pets_por_cpf
from servicos import registrar_servico, relatorios


# Função que controla o menu principal
def menu():

    # Loop infinito pra manter o sistema rodando
    # Só para quando o usuário escolher sair
    while True:

        # Exibe o menu na tela
        print("""
========= PETSHOP =========

1 - Cadastrar Cliente
2 - Atualizar Cliente
3 - Remover Cliente
4 - Cadastrar Pet
5 - Listar Pets por CPF
6 - Registrar Serviço
7 - Relatórios
0 - Sair

===========================
""")

        # Pega a opção digitada pelo usuário
        opcao = input("Escolha uma opção: ")

        # Verifica a opção e executa a função correspondente

        if opcao == "1":
            # Cadastra um novo cliente
            cadastrar_cliente()

        elif opcao == "2":
            # Atualiza os dados de um cliente já existente
            atualizar_cliente()

        elif opcao == "3":
            # Remove um cliente (usando também a lista de pets)
            remover_cliente(pets)

        elif opcao == "4":
            # Cadastra um pet e associa com um cliente
            cadastrar_pet(clientes)

        elif opcao == "5":
            # Mostra os pets a partir do CPF do dono
            listar_pets_por_cpf()

        elif opcao == "6":
            # Registra um serviço feito para um pet
            registrar_servico(clientes, pets)

        elif opcao == "7":
            # Mostra relatórios com os dados do sistema
            relatorios(clientes, pets)

        elif opcao == "0":
            # Encerra o sistema
            print("Sistema encerrado.")
            break

        else:
            # Caso digite algo que não existe no menu
            print("Opção inválida!")


# Inicia o sistema chamando o menu
menu()