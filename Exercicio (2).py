# Limpeza e Correção de Tipos de Dados 
# Pergunta: Você recebeu uma base de dados onde os salários estão formatados como texto (com cifrões e vírgulas) e algumas idades são negativas por erro de digitação. Limpe a coluna de salários convertendo-a para números (float), substitua as idades negativas pelo valor absoluto e calcule a folha de pagamento total.

import pandas as pd # Biblioteca principal para limpeza dos dados
import numpy as np # Biblioteca para operações matemáticas avançadas

# 1. Dados iniciais com erros intencionais de formatação e valores irreais
dados_rh = {
    'Funcionario': ['Ana', 'João', 'Marcos', 'Fernanda'],
    'Idade': [25, -30, 42, -28], # Idades negativas (erro de digitação)
    'Salario_String': ['R$ 3500,00', 'R$ 4200,50', 'R$ 5100,00', 'R$ 3900,75'] # Salários como texto
}

df_rh = pd.DataFrame(dados_rh)
print("--- Dados Brutos (Com erros) ---")
print(df_rh)
print("\nTipos de dados originais:")
print(df_rh.dtypes) # Mostra o tipo de cada coluna (object indica string/texto)

# 2. Corrigir idades negativas usando o valor absoluto (módulo)
# np.abs() transforma qualquer número negativo em positivo
df_rh['Idade'] = np.abs(df_rh['Idade'])

# 3. Limpar a coluna de salário e converter para float
# .str.replace() substitui textos. Primeiro tiramos o 'R$ ' e depois trocamos a ',' por '.'
df_rh['Salario_Numerico'] = df_rh['Salario_String'].str.replace('R$ ', '', regex=False)
df_rh['Salario_Numerico'] = df_rh['Salario_Numerico'].str.replace(',', '.', regex=False)
# astype(float) converte o texto resultante definitivamente para número decimal
df_rh['Salario_Numerico'] = df_rh['Salario_Numerico'].astype(float)

# 4. Remover a coluna antiga de salário que era apenas texto
df_rh.drop(columns=['Salario_String'], inplace=True) # drop() remove colunas ou linhas

print("\n--- Dados Limpos e Tratados ---")
print(df_rh)

# 5. Calcular a soma total da folha de pagamento
folha_total = df_rh['Salario_Numerico'].sum()
print(f"\nCusto Total da Folha de Pagamento: R$ {folha_total:.2f}")