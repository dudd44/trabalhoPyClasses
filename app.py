from models.jogo import Jogo
from services.jogo_service import salvar, carregar

print("========================")
print("=== SISTEMA DE JOGOS ===")
print("========================")

while True:
    print("\nMENU:")
    print("1 - Adicionar jogo")
    print("2 - Listar jogos")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

#cadsatrar jogo

    if opcao == "1":
        print("\nCadsatrar jogo:")

        nome = input("Nome: ")
        genero = input("Gênero: ")
        ano = input("Ano: ")

        jogo = Jogo(nome, genero, ano)
        jogos.append(jogo)
        salvar_Jogos(jogos)
        print("Jogo cadastrado com sucesso!")
        pass

#listar jogos

    elif opcao == "2":
        print("\nListar Jogos:")
        if len(jogos) == 0:
            print("Nenhum jogo cadastrado.")
        else:
            for i, Jogo in enumerate(jogos):
                print("\nJogo", i)
                Jogo.exibir()
        pass

#sair 

    elif opcao == "3":
        print("Saindo...")
        break
    else:
        print("Opção inválida! Tente novamente.")
