#Análise de Processos Regulatórios e Tempos de Resposta
# Pergunta: Simule uma base de dados contendo o tempo (em dias) que diferentes processos regulatórios demoraram para ser avaliados. Identifique processos com dados ausentes, substitua-os pela mediana do tempo, encontre os processos que demoraram mais de 30 dias (considerados "em atraso") e salve esse relatório.

import pandas as pd # Importa pandas para criar e manipular o DataFrame de processos
import numpy as np # Importa numpy para operações estatísticas e tratamento de nulos

# 1. Criação do dicionário simulando dados extraídos de um sistema de processos
dados_processos = {
    'Numero_Processo': ['PRC-001', 'PRC-002', 'PRC-003', 'PRC-004', 'PRC-005', 'PRC-006'],
    'Departamento': ['COMEP', 'ASREG', 'COMEP', 'ASREG', 'ASREG', 'COMEP'],
    'Tempo_Avaliacao_Dias': [12, 45, np.nan, 32, 8, np.nan] # np.nan simula falha na extração dos dados
}

# 2. Conversão do dicionário para um DataFrame do Pandas
df_processos = pd.DataFrame(dados_processos)
print("--- Dados Brutos Extraídos ---")
print(df_processos)

# 3. Calcular a mediana do tempo de avaliação
# A mediana é menos sensível a valores extremos (outliers) do que a média.
# O pandas ignora automaticamente os valores NaN ao calcular a mediana.
mediana_tempo = df_processos['Tempo_Avaliacao_Dias'].median()
print(f"\nMediana de tempo de avaliação: {mediana_tempo} dias")

# 4. Preencher os valores faltantes (NaN) com a mediana calculada
# inplace=True garante que a modificação ocorra diretamente no DataFrame original
df_processos['Tempo_Avaliacao_Dias'].fillna(mediana_tempo, inplace=True)

# 5. Criar uma nova coluna classificando o status do processo
# np.where funciona como um "SE" do Excel: np.where(condicao, valor_se_verdadeiro, valor_se_falso)
df_processos['Status'] = np.where(df_processos['Tempo_Avaliacao_Dias'] > 30, 'Em Atraso', 'Dentro do Prazo')

print("\n--- Dados Processados e Classificados ---")
print(df_processos)

# 6. Filtrar apenas os processos que estão "Em Atraso"
df_atrasados = df_processos[df_processos['Status'] == 'Em Atraso']

# 7. Exportar o relatório de processos atrasados para CSV
nome_relatorio = "relatorio_processos_atrasados.csv"
df_atrasados.to_csv(nome_relatorio, index=False) # index=False evita exportar a coluna de numeração das linhas
print(f"\nRelatório de processos em atraso salvo com sucesso em '{nome_relatorio}'!")