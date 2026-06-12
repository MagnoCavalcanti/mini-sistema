class ItemPedido:
    def __init__(self, nome: str, quantidade: int, preco_unitario: float) -> None:
        if not nome.strip():
            raise ValueError("O nome do item nao pode ser vazio.")
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
        if preco_unitario <= 0:
            raise ValueError("O preco unitario deve ser maior que zero.")

        self.nome = nome.strip()
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario

    def subtotal(self) -> float:
        return self.quantidade * self.preco_unitario
