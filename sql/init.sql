-- Criação de tabelas base
CREATE TABLE IF NOT EXISTS system_metrics (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    service_name VARCHAR(50),
    operation VARCHAR(50),
    duration_ms FLOAT
);

CREATE TABLE IF NOT EXISTS beneficiaries (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    status VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Inserção de dados iniciais para termos o que consultar
INSERT INTO beneficiaries (name, status) VALUES 
('João Silva', 'Ativo'),
('Maria Oliveira', 'Pendente'),
('José Santos', 'Ativo');