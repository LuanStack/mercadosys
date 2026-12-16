
from views.categoria_view import menu_categorias
from views.produto_view import menu_produtos
from views.estoque_view import menu_estoque
from views.venda_view import menu_vendas
from views.historico_venda_view import menu_historico_vendas


def main():
    while True:
        print("\n" + "=" * 45)
        print("                 MERCADOSYS")
        print("        SISTEMA DE GERENCIAMENTO")
        print("=" * 45)

        print("\n1 - Gerenciar categorias")
        print("2 - Gerenciar produtos")
        print("3 - Controle de estoque")
        print("4 - Frente de caixa")
        print("5 - Histórico de vendas")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            menu_categorias()

        elif opcao == "2":
            menu_produtos()

        elif opcao == "3":
            menu_estoque()

        elif opcao == "4":
            menu_vendas()

        elif opcao == "5":
            menu_historico_vendas()

        elif opcao == "0":
            print("\nEncerrando o MercadoSys. Até logo!")
            break

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
