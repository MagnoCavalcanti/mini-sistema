from __future__ import annotations

from abc import ABC, abstractmethod


class EstadoPedido(ABC):
    nome = "estado-desconhecido"

    def adicionar_item(self) -> None:
        return

    @abstractmethod
    def iniciar_preparo(self) -> "EstadoPedido":
        raise NotImplementedError

    @abstractmethod
    def finalizar(self) -> "EstadoPedido":
        raise NotImplementedError

    @abstractmethod
    def cancelar(self) -> "EstadoPedido":
        raise NotImplementedError


class EstadoCriado(EstadoPedido):
    nome = "criado"

    def iniciar_preparo(self) -> "EstadoPedido":
        return EstadoEmPreparo()

    def finalizar(self) -> "EstadoPedido":
        raise ValueError("Nao e permitido finalizar pedido criado.")

    def cancelar(self) -> "EstadoPedido":
        return EstadoCancelado()


class EstadoFinalizado(EstadoPedido):
    nome = "finalizado"

    def adicionar_item(self) -> None:
        raise ValueError("Nao e permitido adicionar item em pedido finalizado.")

    def iniciar_preparo(self) -> "EstadoPedido":
        raise ValueError("Nao e permitido iniciar preparo em pedido finalizado.")

    def finalizar(self) -> "EstadoPedido":
        raise ValueError("Pedido ja esta finalizado.")

    def cancelar(self) -> "EstadoPedido":
        raise ValueError("Nao e permitido cancelar pedido finalizado.")


class EstadoCancelado(EstadoPedido):
    nome = "cancelado"

    def adicionar_item(self) -> None:
        raise ValueError("Nao e permitido adicionar item em pedido cancelado.")
    
    def iniciar_preparo(self) -> "EstadoPedido":
        raise ValueError("Nao e permitido iniciar preparo em pedido cancelado.")

    def finalizar(self) -> "EstadoPedido":
        raise ValueError("Nao e permitido finalizar pedido cancelado.")

    def cancelar(self) -> "EstadoPedido":
        raise ValueError("Pedido ja esta cancelado.")

class EstadoEmPreparo(EstadoPedido):
    nome = "em preparo"

    def adicionar_item(self) -> None:
        raise ValueError("Nao e permitido adicionar item em pedido em preparo.")

    def iniciar_preparo(self) -> "EstadoPedido":
        return self
    
    def finalizar(self) -> "EstadoFinalizado":
        return EstadoFinalizado()
    
    def cancelar(self) -> "EstadoCancelado":
        return EstadoCancelado()




