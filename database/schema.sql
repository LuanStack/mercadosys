
CREATE TABLE IF NOT EXISTS categorias (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL UNIQUE,
    descricao TEXT
);

CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    categoria_id INTEGER NOT NULL,
    nome TEXT NOT NULL,
    codigo_barras TEXT UNIQUE,
    descricao TEXT,
    preco_custo_centavos INTEGER NOT NULL
        CHECK (preco_custo_centavos >= 0),
    preco_venda_centavos INTEGER NOT NULL
        CHECK (preco_venda_centavos > 0),
    quantidade_estoque_milesimos INTEGER NOT NULL DEFAULT 0
        CHECK (quantidade_estoque_milesimos >= 0),
    estoque_minimo_milesimos INTEGER NOT NULL DEFAULT 0
        CHECK (estoque_minimo_milesimos >= 0),
    ativo INTEGER NOT NULL DEFAULT 1
        CHECK (ativo IN (0, 1)),
    FOREIGN KEY (categoria_id) REFERENCES categorias(id)
);

CREATE TABLE IF NOT EXISTS movimentacoes_estoque (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    produto_id INTEGER NOT NULL,
    tipo TEXT NOT NULL
        CHECK (tipo IN ('ENTRADA', 'SAIDA', 'AJUSTE')),
    quantidade_milesimos INTEGER NOT NULL
        CHECK (quantidade_milesimos > 0),
    descricao TEXT,
    data_criacao TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (produto_id) REFERENCES produtos(id)
);

CREATE TABLE IF NOT EXISTS vendas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    total_centavos INTEGER NOT NULL CHECK (total_centavos >= 0),
    forma_pagamento TEXT NOT NULL
        CHECK (forma_pagamento IN ('DINHEIRO', 'PIX', 'CARTAO')),
    valor_recebido_centavos INTEGER NOT NULL
        CHECK (valor_recebido_centavos >= 0),
    troco_centavos INTEGER NOT NULL DEFAULT 0
        CHECK (troco_centavos >= 0),
    situacao TEXT NOT NULL DEFAULT 'CONCLUIDA'
        CHECK (situacao IN ('CONCLUIDA', 'CANCELADA')),
    data_criacao TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS itens_venda (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    venda_id INTEGER NOT NULL,
    produto_id INTEGER NOT NULL,
    quantidade_milesimos INTEGER NOT NULL
        CHECK (quantidade_milesimos > 0),
    preco_unitario_centavos INTEGER NOT NULL
        CHECK (preco_unitario_centavos > 0),
    subtotal_centavos INTEGER NOT NULL
        CHECK (subtotal_centavos >= 0),
    FOREIGN KEY (venda_id) REFERENCES vendas(id),
    FOREIGN KEY (produto_id) REFERENCES produtos(id)
);

CREATE INDEX IF NOT EXISTS indice_produtos_nome
ON produtos(nome);

CREATE INDEX IF NOT EXISTS indice_produtos_codigo_barras
ON produtos(codigo_barras);

CREATE INDEX IF NOT EXISTS indice_movimentacoes_produto
ON movimentacoes_estoque(produto_id);

CREATE INDEX IF NOT EXISTS indice_vendas_data
ON vendas(data_criacao);
