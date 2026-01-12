# Sistema de Controle de Estoque
# Loja de Eletrônicos
# Autor: Diego Rabelo

import os
from colorama import Fore, Style, init


init(autoreset=True)


estoque = {}

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

def pausar():
    input(f"{Fore.YELLOW}\nPressione ENTER para continuar...")

def adicionar_produto():
    limpar_tela()
    print(f"{Fore.CYAN}=== ADICIONAR PRODUTO ===\n")

    nome = input("Nome do produto: ").strip().lower()

    if nome in estoque:
        print(f"{Fore.RED}Produto já cadastrado!")
        pausar()
        return

    preco = float(input("Preço do produto: "))
    quantidade = int(input("Quantidade em estoque: "))

    estoque[nome] = {
        "preco": preco,
        "quantidade": quantidade
    }

    print(f"{Fore.GREEN}\nProduto adicionado com sucesso!")
    pausar()

def atualizar_produto():
    limpar_tela()
    print(f"{Fore.CYAN}=== ATUALIZAR PRODUTO ===\n")

    nome = input("Nome do produto para atualizar: ").strip().lower()

    if nome not in estoque:
        print(f"{Fore.RED}Produto não encontrado!")
        pausar()
        return

    novo_preco = float(input("Novo preço do produto: "))
    nova_quantidade = int(input("Nova quantidade em estoque: "))

    estoque[nome]["preco"] = novo_preco
    estoque[nome]["quantidade"] = nova_quantidade

    print(f"{Fore.GREEN}\nProduto atualizado com sucesso!")
    pausar()

def excluir_produto():
    limpar_tela()
    print(f"{Fore.CYAN}=== EXCLUIR PRODUTO ===\n")

    nome = input("Nome do produto para excluir: ").strip().lower()

    if nome not in estoque:
        print(f"{Fore.RED}Produto não encontrado!")
        pausar()
        return

    del estoque[nome]
    print(f"{Fore.GREEN}\nProduto excluído com sucesso!")
    pausar()

def visualizar_estoque():
    limpar_tela()
    print(f"{Fore.CYAN}=== ESTOQUE ATUAL ===\n")

    if not estoque:
        print(f"{Fore.YELLOW}Estoque vazio.")
        pausar()
        return

    for nome, dados in estoque.items():
        print(f"{Fore.WHITE}Produto: {nome.capitalize()}")
        print(f"{Fore.WHITE}Preço: R$ {dados['preco']:.2f}")
        print(f"{Fore.WHITE}Quantidade: {dados['quantidade']}")
        print("-" * 30)

    pausar()

def menu():
    while True:
        limpar_tela()
        print(f"{Fore.BLUE}=== MENU ===\n")
        print("1 - Adicionar produto")
        print("2 - Atualizar produto")
        print("3 - Excluir produto")
        print("4 - Visualizar estoque")
        print("5 - Sair\n")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_produto()
        elif opcao == "2":
            atualizar_produto()
        elif opcao == "3":
            excluir_produto()
        elif opcao == "4":
            visualizar_estoque()
        elif opcao == "5":
            limpar_tela()
            print(f"{Fore.GREEN}Saindo do sistema...")
            break
        else:
            print(f"{Fore.RED}\nOpção inválida!")
            pausar()


menu()
