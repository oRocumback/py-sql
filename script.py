# /* --- 1. CRIAÇÃO DO BANCO DE DADOS --- */
# CREATE DATABASE IF NOT EXISTS plataforma_cursos_db;
# USE plataforma_cursos_db;

# /* --- 2. CRIAÇÃO DAS TABELAS --- */

# /* Tabela 1: Alunos (Dimensão) */
# CREATE TABLE Alunos (
#     id_aluno INT AUTO_INCREMENT PRIMARY KEY,
#     nome_aluno VARCHAR(100) NOT NULL,
#     estado_aluno CHAR(2) NOT NULL,
#     data_cadastro DATE NOT NULL
# );

# /* Tabela 2: Matriculas (Fato) */
# CREATE TABLE Matriculas (
#     id_matricula INT AUTO_INCREMENT PRIMARY KEY,
#     id_aluno INT,
#     nome_curso VARCHAR(100) NOT NULL,
#     categoria_curso VARCHAR(50),
#     valor_pago DECIMAL(10, 2) NOT NULL,
#     data_matricula DATE NOT NULL,
#     status_progresso VARCHAR(20),
#     avaliacao_curso INT,
#     FOREIGN KEY (id_aluno) REFERENCES Alunos(id_aluno)
# );

# /* --- 3. POPULANDO AS TABELAS --- */

# /* Inserindo 10 Alunos */
# INSERT INTO Alunos (nome_aluno, estado_aluno, data_cadastro) VALUES
# ('Ana Clara', 'SP', '2024-10-01'),
# ('Bruno Mendes', 'RJ', '2024-10-05'),
# ('Carla Viana', 'MG', '2024-10-15'),
# ('Daniel Oliveira', 'SP', '2024-11-01'),
# ('Elisa Ferraz', 'BA', '2024-11-10'),
# ('Felipe Barros', 'RS', '2024-11-20'),
# ('Gabriela Lima', 'RJ', '2024-12-05'),
# ('Heitor Correia', 'MG', '2024-12-15'),
# ('Isabela Matos', 'SP', '2025-01-02'),
# ('Jorge Sampaio', 'BA', '2025-01-10');

# /* Inserindo 20 Matrículas */
# INSERT INTO Matriculas (id_aluno, nome_curso, categoria_curso, valor_pago, data_matricula, status_progresso, avaliacao_curso)
# VALUES
# (1, 'Python para Iniciantes', 'Programação', 199.90, '2024-10-02', 'Concluído', 5),
# (1, 'SQL para Análise de Dados', 'Dados', 249.90, '2024-10-15', 'Em Andamento', 4),

# (2, 'Excel Avançado', 'Negócios', 150.00, '2024-10-06', 'Concluído', 4),

# (3, 'Marketing Digital Essencial', 'Marketing', 129.50, '2024-10-16', 'Iniciante', NULL),

# (4, 'Python para Iniciantes', 'Programação', 199.90, '2024-11-02', 'Concluído', 4),
# (4, 'Python Avançado (POO)', 'Programação', 299.00, '2024-12-01', 'Em Andamento', NULL),

# (5, 'UI/UX Design Básico', 'Design', 180.00, '2024-11-11', 'Concluído', 5),

# (6, 'Excel Avançado', 'Negócios', 150.00, '2024-11-21', 'Em Andamento', 3),

# (7, 'Marketing Digital Essencial', 'Marketing', 129.50, '2024-12-06', 'Concluído', 4),
# (7, 'SQL para Análise de Dados', 'Dados', 249.90, '2024-12-20', 'Iniciante', NULL),

# (8, 'Gestão de Projetos (PMBOK)', 'Negócios', 350.00, '2024-12-16', 'Em Andamento', 4),

# (9, 'Python para Iniciantes', 'Programação', 199.90, '2025-01-03', 'Em Andamento', 5),

# (10, 'Excel Avançado', 'Negócios', 150.00, '2025-01-11', 'Concluído', 3),

# (1, 'Python Avançado (POO)', 'Programação', 299.00, '2025-01-15', 'Iniciante', NULL),

# (3, 'SQL para Análise de Dados', 'Dados', 249.90, '2025-01-20', 'Em Andamento', 4),

# (4, 'Excel Avançado', 'Negócios', 150.00, '2025-01-22', 'Concluído', 4),

# (5, 'Marketing Digital Essencial', 'Marketing', 129.50, '2025-01-25', 'Em Andamento', NULL),

# (7, 'UI/UX Design Básico', 'Design', 180.00, '2025-02-01', 'Em Andamento', 5),

# (9, 'SQL para Análise de Dados', 'Dados', 249.90, '2025-02-05', 'Em Andamento', 5),

# (10, 'Python para Iniciantes', 'Programação', 199.90, '2025-02-10', 'Iniciante', NULL); 

# select * from alunos;
# select * from matriculas

# select nome_curso, estado_aluno from matriculas, alunos

import mysql.connector 
import pandas as pd 
import matplotlib.pyplot as plt 

db_config = {
'host': 'localhost', 
'user': 'root', 
'password': 'senaisp', 
'database': 'plataforma_cursos_db' 
}

query = """
SELECT
a.estado_aluno,
a.id_aluno,
a.nome_aluno,
a.data_cadastro,
m.id_matricula,
m.nome_curso,
m.categoria_curso,
m.valor_pago,
m.data_matricula,
m.status_progresso,
m.avaliacao_curso
FROM
matriculas m
INNER JOIN
alunos a ON m.id_aluno = a.id_aluno
ORDER BY
m.data_matricula;
"""

try:
    conexao = mysql.connector.connect(**db_config)
    
    print("Conexão bem-sucedida!")
    df = pd.read_sql_query(query, conexao)
    
    print(f"Passo 2: Dados extraídos com sucesso. {len(df)} linhas recebidas.")

finally:
    if 'conexao' in locals() and conexao.is_connected():
        conexao.close()
        print("Conexão com o MySQL foi fechada.")

print(df.head())
print("\n")

df['data_matricula'] = pd.to_datetime(df['data_matricula'])

matriculas_por_estado = df.groupby('estado_aluno')['valor_pago'].sum()

matriculas_por_estado = matriculas_por_estado.sort_values(ascending=False)

print("--- Análise 1: Receita Total por Estado ---")
print(matriculas_por_estado)
print("\n")

matriculas_por_dia = df.groupby('data_matricula')['valor_pago'].sum()

print("--- Análise 2: Receita Total por Dia ---")
print(matriculas_por_dia)
print("\n")

matriculas_por_estado.plot(
    kind='bar', # 'kind=bar' (gráfico de barras) é ótimo para categorias
    title='Receita Total por Estado' # Título do gráfico
)
plt.ylabel("Receita Total (R$)") # Legenda do eixo Y
plt.xlabel("Estado (UF)")        # Legenda do eixo X
plt.grid(axis='y', linestyle='--', alpha=0.7) # Grade horizontal
plt.xticks(rotation=0) # Deixa o nome dos estados (SP, RJ) na horizontal
plt.tight_layout() # Ajusta o gráfico
plt.show() # 'show()' exibe a janela do gráfico

matriculas_por_dia.plot(
    kind='line', # 'kind=line' (gráfico de linha) é ótimo para tempo
    title='Evolução da Receita Diária',
    marker='o'
)
plt.ylabel("Receita (R$)")
plt.xlabel("Data do Pedido")
plt.grid(True) # Grade completa
plt.tight_layout()
plt.show() # 'show()' exibe o segundo gráfico

df['valor_pago'] = pd.to_numeric(df['valor_pago'])

receita_total_curso = df.groupby('categoria_curso')['valor_pago'].sum()

receita_total_curso = receita_total_curso.sort_values(ascending=False)

valor_medio_curso = df.groupby('nome_curso')['valor_pago'].mean()

print("--- Análise 1: Receita Total por Curso ---")
print(receita_total_curso)
print("\n")
print(valor_medio_curso)
print("\n")

estado_receita = df.groupby('estado_aluno')['valor_pago'].sum()
estado_receita = estado_receita.sort_values(ascending=False).head(3)


# sp_andamento = df[
#     (df['estado_aluno'] == 'SP') &
#     (df['status_progresso'] == 'Em Andamento')
# ].apply()

sp_andamento = df.groupby[('estado_aluno' == 'SP') & ['status_progreco' == 'Em Andamento']].sum()

print("--- Análise 2: Análise de Alunos ---")
print(estado_receita)
print("\n")
print(sp_andamento)
print("\n")

# df['data_matricula'] = pd.to_datetime(df['valor_pago'])
# df['data_matricula'] = pd.(df['valor_pago'])

# matriculas_mes = df.groupby('data_matricula')[]

# print( "--- Análise 3: Tempo (datetime) ---")
# print()