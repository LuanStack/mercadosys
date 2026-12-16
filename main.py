
from views.categoria_view import menu_categorias
from views.produto_view import menu_produtos


def main():
    while True:
        print("\n" + "=" * 45)
        print("                 MERCADOSYS")
        print("        SISTEMA DE GERENCIAMENTO")
        print("=" * 45)

        print("\n1 - Gerenciar categorias")
        print("2 - Gerenciar produtos")
        print("3 - Controle de estoque (em desenvolvimento)")
        print("4 - Frente de caixa (em desenvolvimento)")
        print("5 - Histórico de vendas (em desenvolvimento)")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            menu_categorias()

        elif opcao == "2":
            menu_produtos()

        elif opcao == "0":
            print("\nEncerrando o MercadoSys. Até logo!")
            break

        elif opcao in ["3", "4", "5"]:
            print("\nEssa funcionalidade será desenvolvida futuramente.")

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
