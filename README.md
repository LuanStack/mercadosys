<div align="center">

# MercadoSys

### Sistema de gerenciamento de supermercado

Sistema desenvolvido em **Python** para gerenciamento de categorias, produtos, estoque e vendas, com persistência de dados em **MySQL**.

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1?style=flat-square&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Git](https://img.shields.io/badge/Git-Versionamento-F05032?style=flat-square&logo=git&logoColor=white)](https://git-scm.com/)
[![GitHub](https://img.shields.io/badge/GitHub-Repositório-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/LuanStack/mercadosys)

[Funcionalidades](#-funcionalidades) · [Tecnologias](#-tecnologias) · [Arquitetura](#-arquitetura) · [Instalação](#-instalação) · [Banco de dados](#-banco-de-dados)

</div>

---

## Sobre o projeto

O **MercadoSys** é um sistema de gerenciamento de supermercado desenvolvido com foco em organização de software, regras de negócio e persistência de dados.

A aplicação possui uma interface de terminal e utiliza uma arquitetura em camadas para separar a interação com o usuário, as regras da aplicação e o acesso ao banco de dados. O projeto foi desenvolvido como prática acadêmica e profissional de **Desenvolvimento de Sistemas**.

## Funcionalidades

### Categorias

- Cadastro de categorias.
- Listagem de categorias cadastradas.
- Pesquisa de categorias.
- Validação de nomes duplicados.

### Produtos

- Cadastro e edição de produtos.
- Associação de produtos às categorias.
- Listagem de produtos.
- Pesquisa por nome ou código de barras.
- Definição de preço de custo e preço de venda.
- Definição de estoque mínimo.
- Desativação lógica de produtos por meio do campo `ativo`.

### Estoque

- Consulta do estoque atual.
- Identificação de produtos com estoque baixo.
- Registro de entradas.
- Registro de saídas.
- Ajustes de quantidade.
- Histórico de movimentações.
- Validação contra estoque negativo.
- Bloqueio de saídas acima da quantidade disponível.

### Frente de caixa

- Consulta de produtos ativos e disponíveis.
- Adição e remoção de itens do carrinho.
- Alteração de quantidades.
- Cálculo de subtotais e total da compra.
- Finalização de vendas.
- Simulação de pagamentos em dinheiro, PIX e cartão.
- Cálculo de troco.
- Atualização automática do estoque após a venda.
- Registro da movimentação de saída vinculada à venda.

### Histórico de vendas

- Listagem de vendas realizadas.
- Consulta de venda por código.
- Visualização dos produtos vendidos.
- Consulta de quantidades, preços e subtotais.
- Visualização do total, valor recebido e troco.

## Tecnologias

| Tecnologia | Utilização |
|:--|:--|
| **Python 3** | Linguagem principal da aplicação. |
| **MySQL** | Armazenamento persistente dos dados. |
| **SQL** | Criação de tabelas, consultas e transações. |
| **mysql-connector-python** | Comunicação entre Python e MySQL. |
| **Git** | Controle de versão do código-fonte. |
| **GitHub** | Hospedagem e colaboração no projeto. |

Também são utilizados recursos da biblioteca padrão do Python, como `decimal` para precisão em valores monetários e `pathlib` para manipulação de caminhos.

## Arquitetura

O projeto utiliza uma arquitetura em camadas. Essa organização separa as responsabilidades do sistema e facilita a manutenção do código.

```text
┌──────────────┐
│    main.py   │  Ponto de entrada da aplicação
└──────┬───────┘
       │
┌──────▼───────┐
│    views/    │  Menus e interação com o usuário
└──────┬───────┘
       │
┌──────▼───────┐
│   services/  │  Validações e regras de negócio
└──────┬───────┘
       │
┌──────▼───────┐
│ repositories/│  Consultas e comandos SQL
└──────┬───────┘
       │
┌──────▼───────┐
│   database/  │  Conexão e estrutura do banco
└──────┬───────┘
       │
┌──────▼───────┐
│    MySQL     │  Persistência dos dados
└──────────────┘
```

### Responsabilidade de cada camada

- **`views/`** — exibe menus, recebe entradas e apresenta informações no terminal.
- **`services/`** — concentra validações e regras de negócio.
- **`repositories/`** — executa consultas e comandos SQL.
- **`database/`** — configura a conexão e inicializa a estrutura do banco.

## Estrutura do projeto

```text
mercadosys/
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
├── requirements.txt
├── .gitignore
└── README.md
```

## Banco de dados

O MercadoSys utiliza o banco de dados **MySQL**, que pode ser executado localmente com o XAMPP ou com qualquer servidor MySQL compatível.

O banco utilizado pelo sistema é:

```text
mercadosys
```

### Tabelas principais

| Tabela | Descrição |
|:--|:--|
| `categorias` | Armazena as categorias dos produtos. |
| `produtos` | Armazena nome, código de barras, categoria, preços, estoque e status do produto. |
| `movimentacoes_estoque` | Registra entradas, saídas e ajustes realizados no estoque. |
| `vendas` | Armazena os registros das vendas realizadas. |
| `itens_venda` | Armazena os produtos, quantidades e valores associados a cada venda. |

### Tratamento de valores

O sistema adota regras específicas para manter a precisão dos dados:

- Valores monetários são tratados com `Decimal` no Python.
- Valores monetários são armazenados como `DECIMAL(10, 2)` no MySQL.
- Os valores são registrados em reais (BRL).
- Quantidades são armazenadas como inteiros em milésimos.
- Exemplo: `1,500 kg` ou `1,500 unidade` é armazenado como `1500`.

As operações de venda e movimentação de estoque utilizam transações com `commit` para preservar a consistência das informações.

## Instalação

### Pré-requisitos

Antes de iniciar, certifique-se de ter instalado:

- [Python 3](https://www.python.org/downloads/);
- [Git](https://git-scm.com/downloads);
- MySQL ou XAMPP com o serviço MySQL ativo;
- Um sistema operacional Linux, Windows ou macOS.

### 1. Clone o repositório

```bash
git clone https://github.com/LuanStack/mercadosys.git
cd mercadosys
```

### 2. Crie o ambiente virtual

#### Linux e macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

O arquivo `requirements.txt` deve incluir o pacote `mysql-connector-python`.

### 4. Configure a conexão com o banco

Abra o arquivo `database/connection.py` e confira os parâmetros de conexão:

```python
host = "localhost"
user = "root"
password = ""
database = "mercadosys"
```

Os valores acima são apenas um exemplo comum para ambientes locais. Use as credenciais configuradas no seu servidor MySQL.

### 5. Inicialize o banco de dados

Com o MySQL ativo, execute:

```bash
python -m database.init_db
```

Esse comando utiliza o arquivo `database/schema.sql` para criar o banco e as tabelas necessárias.

### 6. Execute o sistema

```bash
python main.py
```

## Segurança da configuração

Não publique senhas, tokens ou outras credenciais diretamente no repositório. Em ambientes de produção, prefira variáveis de ambiente ou um arquivo de configuração que não seja versionado.

O arquivo `.gitignore` deve impedir o envio de arquivos sensíveis e do ambiente virtual para o GitHub.

## Observações

- A aplicação utiliza uma interface baseada em terminal.
- A persistência dos dados é feita no MySQL.
- As vendas atualizam o estoque e registram as movimentações correspondentes.
- Os pagamentos são simulados localmente.
- Não há integração com gateways ou operadoras de pagamento reais.
- O projeto está em evolução contínua para fins acadêmicos e práticos.

## Desenvolvedores

- **Luan Moraes** — [GitHub](https://github.com/LuanStack)
- **Lucas Mariano**
- **Lucas Coelho**

## Repositório

[![Acessar repositório](https://img.shields.io/badge/Acessar%20repositório-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/LuanStack/mercadosys)

---

<div align="center">

Desenvolvido como prática de **Desenvolvimento de Sistemas** com Python e MySQL.

</div>
