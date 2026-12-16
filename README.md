
# MercadoSys Python

Sistema de gerenciamento de supermercado desenvolvido em Python.

## Objetivo

Gerenciar produtos, categorias, estoque e vendas por meio de uma interface de terminal.

## Tecnologias

- Python 3
- SQLite3
- Programação Orientada a Objetos
- Arquitetura em camadas
- unittest

## Funcionalidades previstas

- Gestão de produtos e categorias
- Controle de estoque
- Frente de caixa (PDV)
- Registro de vendas
- Histórico e relatórios

## Execução

Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

Execute o sistema:

```bash
python main.py
```

## Estrutura

- database: conexão e estrutura do banco de dados.
- models: entidades do sistema.
- repositories: acesso aos dados.
- services: regras de negócio.
- views: interface de terminal.
- tests: testes automatizados.
