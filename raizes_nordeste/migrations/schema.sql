-- Estrutura da Tabela de Usuários (Segurança/LGPD)
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'USER'
);

-- Estrutura da Tabela de Pedidos (Multicanalidade)
CREATE TABLE pedidos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER NOT NULL,
    canal_pedido VARCHAR(50) NOT NULL, -- TOTEM, MOBILE, WEB
    valor_total FLOAT NOT NULL,
    status VARCHAR(50) NOT NULL -- COZINHA, ENTREGUE, RECUSADO
);

-- Índices para otimização de busca (Boas Práticas de Engenharia)
CREATE INDEX idx_user_email ON users(email);
CREATE INDEX idx_pedido_canal ON pedidos(canal_pedido);