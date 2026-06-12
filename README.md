# Mini Sistema de Pedidos

## Nome do sistema escolhido
Mini Sistema de Pedidos

## Linguagem usada
Python 3

## Formato escolhido
Linha de comando (CLI)

## Como executar
1. Abra o terminal na pasta do projeto.
2. Crie o ambiente virtual:

```bash
python -m venv .venv
```

3. Ative o ambiente virtual:

- Windows PowerShell:
```powershell
.\.venv\Scripts\Activate.ps1
```

- Windows CMD:
```bat
.\.venv\Scripts\activate.bat
```

- Linux/macOS:
```bash
source .venv/bin/activate
```

4. Execute:

```bash
python main.py
```

## Padrões usados
- **Facade (estrutural):** centraliza operações do sistema na classe `PedidoFacade` (`facade/pedido_facade.py`), simplificando o uso pelo `main.py`.
- **State (comportamental):** controla o comportamento do pedido por estado (`criado`, `finalizado`, `cancelado`) em `estados/estado_pedido.py`, aplicado em `entidades/pedido.py`.
