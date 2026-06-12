from __future__ import annotations

from dataclasses import dataclass, field
from typing import List

from entidades.item_pedido import ItemPedido
from estados.estado_pedido import EstadoCriado, EstadoPedido


@dataclass
class Pedido:
    id_pedido: int
    itens: List[ItemPedido] = field(default_factory=list)
    estado: EstadoPedido = field(default_factory=EstadoCriado)

    def adicionar_item(self, nome: str, quantidade: int, preco_unitario: float) -> None:
        self.estado.adicionar_item()
        item = ItemPedido(nome=nome, quantidade=quantidade, preco_unitario=preco_unitario)
        self.itens.append(item)

    def iniciar_preparo(self) -> None:
        if self.estado.nome in {"criado"}:
            self.estado = self.estado.iniciar_preparo()
        else:
            raise ValueError(f"Nao e permitido iniciar preparo em estado '{self.estado.nome}'.")

    def calcular_total(self) -> float:
        return sum(item.subtotal() for item in self.itens)

    def pode_finalizar(self) -> tuple[bool, str]:
        if self.estado.nome in {"finalizado", "cancelado", "criado"}:
            return False, f"Pedido em estado '{self.estado.nome}' nao pode ser finalizado."
        if not self.itens:
            return False, "Nao e permitido finalizar pedido sem itens."
        if self.calcular_total() < 10:
            return False, "Pedido so pode ser finalizado com total maior ou igual a 10."
        return True, "Pedido apto para finalizacao."

    def finalizar(self) -> None:
        pode, motivo = self.pode_finalizar()
        if not pode:
            raise ValueError(motivo)
        self.estado = self.estado.finalizar()

    def cancelar(self) -> None:
        self.estado = self.estado.cancelar()
