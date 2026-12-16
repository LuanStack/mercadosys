# MercadoSys — Sistema de Gerenciamento de Supermercado

Sistema de gerenciamento de supermercado desenvolvido em Python, com interface de terminal e banco de dados SQLite.

O MercadoSys foi desenvolvido com o objetivo de aplicar conceitos de programação, banco de dados e arquitetura de software na construção de um sistema capaz de gerenciar produtos, categorias, estoque e vendas.

## Funcionalidades

### 1. Gerenciamento de categorias
- Cadastro de categorias.
- Listagem de categorias cadastradas.
- Pesquisa de categorias.
- Validação de nomes duplicados.

### 2. Gerenciamento de produtos
- Cadastro de produtos.
- Associação de produtos às categorias.
- Listagem de produtos.
- Pesquisa por nome ou código de barras.
- Edição de informações.
- Desativação de produtos.
- Definição de preço de custo e preço de venda.
- Definição de estoque mínimo.

### 3. Controle de estoque
- Consulta de estoque.
- Registro de entradas.
- Registro de saídas.
- Ajustes de quantidade.
- Histórico de movimentações.
- Validação para impedir estoque negativo.

### 4. Frente de caixa
- Consulta de produtos disponíveis.
- Adição de produtos ao carrinho.
- Remoção de produtos do carrinho.
- Alteração de quantidades.
- Cálculo de subtotais e total da compra.
- Finalização de vendas.
- Simulação de pagamentos em dinheiro, PIX e cartão.
- Cálculo de troco.
- Atualização automática do estoque após uma venda.

### 5. Histórico de vendas
- Listagem de vendas realizadas.
- Consulta de uma venda pelo código.
- Visualização dos produtos vendidos.
- Consulta de quantidades, preços e subtotais.
- Visualização do total, valor recebido e troco.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem de programação |
| SQLite | Banco de dados relacional |
| SQL | Criação e consulta de tabelas |
| Git | Controle de versão |
| GitHub | Hospedagem do código-fonte |

O projeto utiliza também módulos da biblioteca padrão do Python, como `sqlite3`, `pathlib` e `decimal`.

## Arquitetura do projeto

O sistema utiliza uma arquitetura organizada em camadas, separando a interface, as regras de negócio e o acesso ao banco de dados.

- **Views:** responsáveis pela interação com o usuário.
- **Services:** responsáveis pelas regras de negócio e validações.
- **Repositories:** responsáveis pelas operações no banco de dados.
- **Database:** responsável pela conexão e estrutura do banco.
- **Models:** destinado à organização dos modelos de dados.

## Estrutura de pastas

```text
mercadosys-python/
│
├── database/
│   ├── connection.py
│   ├── init_db.py
│   └── schema.sql
│
├── repositories/
│   ├── categoria_repository.py
│   ├── produto_repository.py
│   ├── estoque_repository.py
│   ├── venda_repository.py
│   └── historico_venda_repository.py
│
├── services/
│   ├── categoria_service.py
│   ├── produto_service.py
│   ├── estoque_service.py
│   ├── venda_service.py
│   └── historico_venda_service.py
│
├── views/
│   ├── categoria_view.py
│   ├── produto_view.py
│   ├── estoque_view.py
│   ├── venda_view.py
│   └── historico_venda_view.py
│
├── tests/
│   └── teste_environment.py
│
├── main.py
├── mercadosys.db
├── requirements.txt
├── .gitignore
└── README.md
```

O arquivo `mercadosys.db` é criado automaticamente na inicialização do banco de dados e armazena as informações do sistema. Ele não precisa ser enviado ao GitHub para que o projeto seja executado.

## Banco de dados

O MercadoSys utiliza SQLite, um banco de dados relacional que armazena suas informações em um arquivo local.

O banco contém cinco tabelas principais:

| Tabela | Descrição |
|---|---|
| `categorias` | Armazena as categorias dos produtos. |
| `produtos` | Armazena os dados dos produtos e quantidades em estoque. |
| `movimentacoes_estoque` | Registra entradas, saídas e ajustes. |
| `vendas` | Armazena os registros das vendas. |
| `itens_venda` | Armazena os produtos associados a cada venda. |

### Tratamento de valores

Para evitar problemas de precisão nos cálculos:

- Valores monetários são armazenados em centavos inteiros.
- Quantidades são armazenadas em milésimos inteiros.

## Como executar o projeto

### 1. Pré-requisitos

- Python instalado.
- Git instalado.
- Sistema operacional Linux, Windows ou macOS.

### 2. Clonar o repositório

```bash
git clone https://github.com/LuanStack/mercadosys.git
```

Acesse a pasta:

```bash
cd mercadosys
```

### 3. Criar o ambiente virtual

```bash
python3 -m venv .venv
```

### 4. Ativar o ambiente virtual

Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 5. Inicializar o banco de dados

```bash
python -m database.init_db
```

Esse comando cria o arquivo do banco de dados e suas tabelas, caso ainda não existam.

### 6. Executar o sistema

```bash
python main.py
```

## Observações

- O sistema possui interface baseada em terminal.
- O banco de dados é local e utiliza SQLite.
- As operações de venda e movimentação de estoque utilizam transações para manter a consistência dos dados.
- O pagamento é simulado, não existe integração com instituições financeiras ou operadoras de cartão.
- O projeto está em desenvolvimento e poderá receber novas funcionalidades e melhorias.

## Desenvolvedores

**Luan Moraes|Lucas Mariano|Lucas Coelho**

Projeto desenvolvido como prática de Desenvolvimento de Sistemas, com foco em Python, banco de dados e organização de software.

## Repositório

[GitHub — MercadoSys](https://github.com/LuanStack/mercadosys)