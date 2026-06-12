from facade.pedido_facade import PedidoFacade


def exibir_menu() -> None:
    print("\n=== MINI SISTEMA DE PEDIDOS ===")
    print("1 - Criar pedido")
    print("2 - Adicionar item")
    print("3 - Iniciar preparo")
    print("4 - Calcular total")
    print("5 - Validar se pode finalizar")
    print("6 - Finalizar pedido")
    print("7 - Cancelar pedido")
    print("8 - Mostrar resumo")
    print("0 - Sair")


def ler_int(mensagem: str) -> int:
    valor = input(mensagem).strip()
    return int(valor)


def ler_float(mensagem: str) -> float:
    valor = input(mensagem).strip().replace(",", ".")
    return float(valor)


def aguardar_confirmacao() -> None:
    input("\nPressione Enter para voltar ao menu...")


def executar() -> None:
    facade = PedidoFacade()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opcao: ").strip()

        try:
            if opcao == "1":
                pedido = facade.criar_pedido()
                print(f"Pedido #{pedido.id_pedido} criado com sucesso.")

            elif opcao == "2":
                nome = input("Nome do item: ").strip()
                quantidade = ler_int("Quantidade: ")
                preco_unitario = ler_float("Preco unitario: ")
                facade.adicionar_item(nome=nome, quantidade=quantidade, preco_unitario=preco_unitario)
                print("Item adicionado com sucesso.")

            elif opcao == "3":
                facade.iniciar_preparo()

            elif opcao == "4":
                total = facade.calcular_total()
                print(f"Total atual do pedido: R$ {total:.2f}")

            elif opcao == "5":
                pode, motivo = facade.validar_finalizacao()
                if pode:
                    print(f"Validacao: OK - {motivo}")
                else:
                    print(f"Validacao: BLOQUEADO - {motivo}")

            elif opcao == "6":
                facade.finalizar_pedido()
                print("Pedido finalizado com sucesso.")

            elif opcao == "7":
                facade.cancelar_pedido()
                print("Pedido cancelado com sucesso.")

            elif opcao == "8":
                print("\n" + facade.resumo_pedido())

            elif opcao == "0":
                print("Encerrando o sistema. Ate logo.")
                break

            else:
                print("Opcao invalida. Tente novamente.")

        except ValueError as erro:
            print(f"Erro de validacao: {erro}")
        except Exception as erro:
            print(f"Erro inesperado: {erro}")
        finally:
            if opcao != "0":
                aguardar_confirmacao()


if __name__ == "__main__":
    executar()
