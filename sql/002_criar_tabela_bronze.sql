CREATE TABLE IF NOT EXISTS bronze.repasses (
    ano_mes TEXT,
    cod_municipio_siafi TEXT,
    tipo_transferencia TEXT,
    funcao TEXT,
    subfuncao TEXT,
    cod_orgao TEXT,
    orgao TEXT,
    cod_unidade_gestora TEXT,
    unidade_gestora TEXT,
    cod_programa TEXT,
    programa TEXT,
    cod_acao TEXT,
    acao TEXT,
    linguagem_cidada TEXT,
    valor TEXT,
    csv_origem TEXT, 
    importado_em TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

-- HISTÓRICO: tabela do desenho antigo (carga via CSV do Portal).
-- Substituída por bronze.recursos_recebidos (003), que usa as colunas da API.
-- Mantida só como registro. Pela decisão D1, a bronze do Volume 1 fica no S3.