from __future__ import annotations

from typing import Optional

from entidades.pedido import Pedido


class PedidoFacade:
    def __init__(self) -> None:
        self._proximo_id = 1
        self.pedido_atual: Optional[Pedido] = None

    def criar_pedido(self) -> Pedido:
        pedido = Pedido(id_pedido=self._proximo_id)
        self._proximo_id += 1
        self.pedido_atual = pedido
        return pedido

    def _obter_pedido(self) -> Pedido:
        if not self.pedido_atual:
            raise ValueError("Nenhum pedido criado. Use a opcao 'Criar pedido' primeiro.")
        return self.pedido_atual

    def adicionar_item(self, nome: str, quantidade: int, preco_unitario: float) -> None:
        pedido = self._obter_pedido()
        pedido.adicionar_item(nome=nome, quantidade=quantidade, preco_unitario=preco_unitario)

    def iniciar_preparo(self) -> None:
        pedido = self._obter_pedido()
        pedido.iniciar_preparo()
        print(f"Pedido #{pedido.id_pedido} iniciado com sucesso.")

    def calcular_total(self) -> float:
        pedido = self._obter_pedido()
        return pedido.calcular_total()

    def validar_finalizacao(self) -> tuple[bool, str]:
        pedido = self._obter_pedido()
        return pedido.pode_finalizar()

    def finalizar_pedido(self) -> None:
        pedido = self._obter_pedido()
        pedido.finalizar()

    def cancelar_pedido(self) -> None:
        pedido = self._obter_pedido()
        pedido.cancelar()

    def status_pedido(self) -> str:
        pedido = self._obter_pedido()
        return pedido.estado.nome

    def resumo_pedido(self) -> str:
        pedido = self._obter_pedido()
        if not pedido.itens:
            itens_str = "Sem itens."
        else:
            linhas = []
            for idx, item in enumerate(pedido.itens, start=1):
                linhas.append(
                    f"{idx}. {item.nome} | qtd: {item.quantidade} | unit: R$ {item.preco_unitario:.2f} | subtotal: R$ {item.subtotal():.2f}"
                )
            itens_str = "\n".join(linhas)

        return (
            f"Pedido #{pedido.id_pedido}\n"
            f"Estado: {pedido.estado.nome}\n"
            f"Itens:\n{itens_str}\n"
            f"Total: R$ {pedido.calcular_total():.2f}"
        )
