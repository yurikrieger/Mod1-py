#Análise de Notas de Alunos e ExportaçãoPergunta: Dado um dicionário com nomes de alunos e suas respectivas notas em três provas (algumas notas podem estar faltando), crie um DataFrame, preencha as notas faltantes com a nota mínima (0), calcule a média de cada aluno e filtre apenas os alunos aprovados (média $\ge$ 7.0). Salve os aprovados em um CSV.

import pandas as pd # Importa a biblioteca Pandas para manipulação de DataFrames
import numpy as np # Importa NumPy para operações matemáticas

# 1. Dados de entrada fornecidos com as notas dos alunos
dados_alunos = {
    'Aluno': ['Lucas', 'Mariana', 'Pedro', 'Juliana', 'Rafael'],
    'Prova_1': [8.5, 7.0, np.nan, 9.0, 6.5], # np.nan representa um valor ausente
    'Prova_2': [9.0, np.nan, 5.5, 9.5, 7.0],
    'Prova_3': [8.0, 8.5, 4.0, 10.0, np.nan]
}

# 2. Criação do DataFrame a partir do dicionário
df_notas = pd.DataFrame(dados_alunos)
print("--- DataFrame Original ---")
print(df_notas)

# 3. Preencher os valores faltantes (NaN) com 0
# Usamos o método fillna() passando o valor 0. O inplace=True aplica a mudança no próprio DataFrame.
df_notas.fillna(0, inplace=True)
print("\n--- DataFrame após preencher notas faltantes ---")
print(df_notas)

# 4. Calcular a média das três provas para cada aluno
# O argumento axis=1 indica que a média deve ser calculada nas linhas (entre as colunas das provas)
df_notas['Media_Final'] = df_notas[['Prova_1', 'Prova_2', 'Prova_3']].mean(axis=1)

# 5. Filtrar os alunos aprovados (Média Final >= 7.0)
df_aprovados = df_notas[df_notas['Media_Final'] >= 7.0]
print("\n--- Alunos Aprovados ---")
print(df_aprovados)

# 6. Salvar o resultado filtrado em um arquivo CSV
nome_arquivo = "alunos_aprovados.csv"
df_aprovados.to_csv(nome_arquivo, index=False) # index=False evita a criação de uma coluna de índices numéricos no CSV
print(f"\nArquivo '{nome_arquivo}' gerado com sucesso!")