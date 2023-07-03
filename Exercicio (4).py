# Trabalhando com Datas e Séries Temporais (Datetime)
# Pergunta: Você tem uma base de dados contendo datas de cadastro de usuários em formato de texto (string). Converta essas strings para o formato de data (datetime) do Pandas, descubra em qual mês ocorreram mais cadastros e calcule quantos dias se passaram desde o cadastro até uma data de referência.

import pandas as pd # Pandas possui ferramentas robustas para lidar com datas e tempo

# 1. Dados simulados onde as datas estão em formato de texto (string)
dados_datas = {
    'ID': [1, 2, 3, 4, 5],
    'Data_Cadastro_Str': ['2025-01-15', '2025-02-20', '2025-02-10', '2025-03-05', '2025-02-28']
}
df_datas = pd.DataFrame(dados_datas)

# 2. Verificar os tipos iniciais (Data_Cadastro_Str será reconhecida como "object" / texto)
print("--- Tipos de Dados Antes da Conversão ---")
print(df_datas.dtypes)

# 3. Converter a coluna de texto para o tipo datetime do Pandas
# pd.to_datetime() é a função principal para interpretar strings como datas
df_datas['Data_Cadastro'] = pd.to_datetime(df_datas['Data_Cadastro_Str'])

print("\n--- Tipos de Dados Após a Conversão ---")
print(df_datas.dtypes) # Agora será 'datetime64[ns]'

# 4. Extrair o Mês de cada data
# A propriedade .dt permite acessar características específicas de datas (dia, mês, ano)
df_datas['Mes_Cadastro'] = df_datas['Data_Cadastro'].dt.month

# 5. Identificar o mês com mais cadastros
# value_counts() conta ocorrências. idxmax() pega o índice (nome do mês, neste caso) com a maior contagem.
mes_campeao = df_datas['Mes_Cadastro'].value_counts().idxmax()
print(f"\nO mês com o maior número de cadastros foi o mês {mes_campeao}.")

# 6. Calcular a diferença em dias entre a data de cadastro e uma data limite (ex: 2026-01-01)
data_referencia = pd.to_datetime('2026-01-01') # Definindo a data limite também como datetime
# Subtrair datas gera um objeto 'timedelta'. Usamos .dt.days para extrair apenas o número inteiro de dias.
df_datas['Dias_Ate_Referencia'] = (data_referencia - df_datas['Data_Cadastro']).dt.days

print("\n--- DataFrame Final com Cálculos de Tempo ---")
# Dropamos a coluna de string original para limpar a tabela
print(df_datas.drop(columns=['Data_Cadastro_Str']))