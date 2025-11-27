# main.py

from models.carro import Carro

MARCAS = {
    "1": "Fiat",
    "2": "Chevrolet",
    "3": "Volkswagen"
}

MODELOS_POR_MARCA = {
    "Fiat": {
        "1": "Uno",
        "2": "Argo",
        "3": "Mobi"
    },
    "Chevrolet": {
        "1": "Onix",
        "2": "Tracker",
        "3": "S10"
    },
    "Volkswagen": {
        "1": "Gol",
        "2": "Polo",
        "3": "T-Cross"
    }
}

def escolher_marca():
    print("Escolha a marca:")
    for key, value in MARCAS.items():
        print(f"{key} - {value}")

    while True:
        opcao = input("Opção: ")
        if opcao in MARCAS:
            return MARCAS[opcao]
        print("Opção de marca inválida! Tente novamente.")

def escolher_modelo(marca_selecionada):
    modelos = MODELOS_POR_MARCA.get(marca_selecionada, {})
    
    if not modelos:
        print(f"Não há modelos cadastrados para a marca {marca_selecionada}.")
        return input("Digite o modelo livremente: ")

    print(f"Escolha o modelo de {marca_selecionada}:")
    for key, value in modelos.items():
        print(f"{key} - {value}")
    
    while True:
        opcao = input("Opção: ")
        if opcao in modelos:
            return modelos[opcao]
        print("Opção de modelo inválida! Tente novamente.")

def validar_ano():
    while True:
        ano = input("Ano: ")
        if ano.isdigit() and len(ano) == 4:
            return ano
        print("Ano inválido! Digite apenas números (4 dígitos).")

def menu():
    print("\n=== SISTEMA DE CADASTRO DE CARROS ===")
    print("1 - Cadastrar carro")
    print("2 - Listar carros")
    print("0 - Sair")
    return input("Escolha uma opção: ")

while True:
    opcao = menu()

    if opcao == "1":
        print("\n--- CADASTRAR CARRO ---")
        marca = escolher_marca()
        modelo = escolher_modelo(marca)
        ano = validar_ano()

        carro = Carro(marca, modelo, ano)
        carro.salvar_carro()

        print("Carro salvo com sucesso!")

    elif opcao == "2":
        print("\n--- LISTA DE CARROS ---")

        lista = Carro("", "", "").carregar_todos()

        if not lista:
            print("Nenhum carro cadastrado ainda.")
        else:
            print("-" * 40)
            print(f"{'MARCA':<15}{'MODELO':<15}{'ANO':<10}")
            print("-" * 40)
            for c in lista:
                print(f"{c['marca']:<15}{c['modelo']:<15}{c['ano']:<10}")
            print("-" * 40)
            
    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")

