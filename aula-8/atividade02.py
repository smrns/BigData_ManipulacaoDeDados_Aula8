import pandas as pd 
import numpy as np 

try:
    print('Obtendo os dados...')

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')
    
    # Agrupando por 'mes_ano' para responder às novas solicitações do conselho
    df_temporal = df_ocorrencias[['mes_ano', 'estelionato']].groupby('mes_ano', as_index=False).sum()

except Exception as e:
    print(f'Erro ao obter os dados: {e}')
    exit()


try:
    print('Analisando as informações temporais dos estelionatos...\n')
    
    array_estelionato = np.array(df_temporal['estelionato'])
    total_geral = np.sum(array_estelionato)

    # 1. Identificação dos extremos (Maiores e Menores)
    idx_max = df_temporal['estelionato'].idxmax()
    idx_min = df_temporal['estelionato'].idxmin()

    mes_ano_max = df_temporal.loc[idx_max, 'mes_ano']
    qtd_max = df_temporal.loc[idx_max, 'estelionato']
    pct_max = (qtd_max / total_geral) * 100

    mes_ano_min = df_temporal.loc[idx_min, 'mes_ano']
    qtd_min = df_temporal.loc[idx_min, 'estelionato']
    pct_min = (qtd_min / total_geral) * 100

    # 2. Medidas Estatísticas de Distribuição Temporal
    media_mensal = np.mean(array_estelionato)
    mediana_mensal = np.median(array_estelionato)
    
    q1 = np.quantile(array_estelionato, 0.25) 
    q3 = np.quantile(array_estelionato, 0.75)
    iqr = q3 - q1  # Intervalo Interquartil

    # --- APRESENTAÇÃO DOS RESULTADOS ---
    print(40 * '=')
    print('       RELATÓRIO DE SEGURANÇA PÚBLICA     ')
    print(40 * '=')
    print(f'Total acumulado no período: {total_geral:,} casos.\n')

    print(f'>> Período com MAIOR volume de casos:')
    print(f'   Mês/Ano: {mes_ano_max} | Total: {qtd_max:,} ocorrências')
    print(f'   Representa {pct_max:.2f}% do total histórico.')
    print(40 * '-')

    print(f'>> Período com MENOR volume de casos:')
    print(f'   Mês/Ano: {mes_ano_min} | Total: {qtd_min:,} ocorrências')
    print(f'   Representa {pct_min:.2f}% do total histórico.')
    print(40 * '-')

    print('\n>> Análise Estatística da Distribuição Mensal:')
    print(f'   Média Mensal: {media_mensal:.2f}')
    print(f'   Mediana Mensal: {mediana_mensal:.2f}')
    print(f'   25% dos meses tiveram até: {q1:.2f} casos (Baixa concentração)')
    print(f'   75% dos meses tiveram até: {q3:.2f} casos (Alta concentração)')
    print(f'   Dispersão (IQR): {iqr:.2f} ocorrências')
    print(40 * '=')

    # 3. Identificação de Padrões / Tendência simples
    # Ordenando temporalmente para entender a evolução (o formato original do ISP costuma ser AAAAMM)
    df_temporal_ordenado = df_temporal.sort_values(by='mes_ano')
    print('\n>> Diagnóstico de Tendência para o Conselho:')
    
    primeira_metade_media = df_temporal_ordenado['estelionato'].head(len(df_temporal_ordenado)//2).mean()
    segunda_metade_media = df_temporal_ordenado['estelionato'].tail(len(df_temporal_ordenado)//2).mean()
    
    if segunda_metade_media > primeira_metade_media:
        print('   ALERTA: Os dados indicam uma TENDÊNCIA DE CRESCIMENTO dos crimes de estelionato ao longo do tempo.')
    else:
        print('   NOTA: Os dados indicam estabilidade ou TENDÊNCIA DE QUEDA nos crimes de estelionato ao longo do tempo.')

except Exception as e:
    print(f'Erro ao calcular as informações: {e}')


# ---------------------------------------------------------------------------------------------------------------------------------
# Correção do Professor

import pandas as pd 
import numpy as np 

try:
    print('Obtendo os dados')

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')
    df_estelionatos = df_ocorrencias[['mes_ano', 'estelionato']]
    df_estelionatos = df_estelionatos.groupby('mes_ano', as_index=False)['estelionato'].sum()

except Exception as e:
    print(f'Erro ao obter os dados: {e}')
    exit()

#Calculando medidas estatisticas
try:
    print('Analisando as informações temporais dos estelionatos...')
    array_estelionatos = np.array(df_estelionatos['estelionato'])
    media = np.mean(array_estelionatos)
    mediana = np.median(array_estelionatos)
    distancia = abs((media - mediana) / mediana * 100)

    print(50 * '=')
    print(f'\nMedidas de Tendências Centrais')
    print(f'Média: {media}')
    print(f'Mediana: {mediana}')
    print(f'Distancia entre media e mediana: {distancia} %\n')
    print(50 * '=')
   
    #Aqui o q2 é a mediana
    q1 = np.quantile(array_estelionatos, 0.25)
    #q1 = np.quantile(array_estelionatos, 0.25, method='weibull')
    q3 = np.quantile(array_estelionatos, 0.75)

    # meses maiores
    df_estelionato_maiores = df_estelionatos[df_estelionatos['estelionato'] < q1]
    # meses menores
    df_estelionato_menores = df_estelionatos[df_estelionatos['estelionato'] > q1]

    print(50 * '=')
    print(f'\nMes_Ano com mais estelionatos')
    print(df_estelionato_maiores.sort_values(by='estelionato', ascending=False).head(30))
    print(50 * '=')
    print(f'\nMes_Ano com menos estelionatos')
    print(df_estelionato_menores.sort_values(by='estelionato', ascending=True).head(30))
    print(50 * '=')

except Exception as e:
    print(f'Erro ao calcular as medidas.. {e}')
    exit()
