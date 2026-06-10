import pandas as pd 
import numpy as np 

#Obtendo os dados

try:
    print('Obtendo os dados')

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    #iso-8859-1 | utf-8 | latin1 | cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')
    
    #Delimitando as variaveis
    df_roubo_veiculo = df_ocorrencias[['munic', 'roubo_veiculo']]

    #Agrupando e quantificando as variaveis quantitativa
    df_roubo_veiculo = df_roubo_veiculo.groupby('munic', as_index=False)['roubo_veiculo'].sum()


    #Ordenando em decrescente:
    df_roubo_veiculo = df_roubo_veiculo.sort_values(by='roubo_veiculo', ascending=False)

    print(df_roubo_veiculo)

except Exception as e:
    print(f'Erro ao obter os dados: {e}')
    exit

# Obtendo informações
try:
    print('Obtendo as informações a cerca dos roubos de veículos..')
    array_roubo_veiculo = np.array(df_roubo_veiculo['roubo_veiculo'])

    media_roubo_veiculo = np.mean(array_roubo_veiculo)
    mediana_roubo_veiculo = np.median(array_roubo_veiculo)
    distancia = abs((media_roubo_veiculo - mediana_roubo_veiculo) / mediana_roubo_veiculo)

    print(f'\n Medidas de Tendências Centrais')
    print(f'Média: {media_roubo_veiculo}')
    print(f'Mediana: {mediana_roubo_veiculo}')
    print(f'Distancia entre média e mediana: {distancia}')
    print(40 * '-')


    # Obtendo as quartis
    q1 = np.quantile(array_roubo_veiculo, 0.25) 
    q2 = np.quantile(array_roubo_veiculo, 0.50)
    q3 = np.quantile(array_roubo_veiculo, 0.75)

    print(f'\n Medidas de Posição')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')
    print(40 * '-')

    #Menores (09/06/2026)
    df_roubo_veiculo_menores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] < q1]

    #Maiores (09/06/2026)
    df_roubo_veiculo_maiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] > q3]
    
    print(f'\n Municípios com MAIS roubos')
    print(df_roubo_veiculo_maiores)
    print(40 * '-')
    print(f'\n Municípios com MENOS roubos')
    print(df_roubo_veiculo_menores.sort_values(by='roubo_veiculo' , ascending=True))

except Exception as e:
    print(f'Erro ao calcular as informações..')