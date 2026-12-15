import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as stats

def plotHistMultDist(data, dist_names, pMin=0.05, colName=''):
    # constrói o histograma das distribuições
    plt.figure(figsize=(12, 7)) # tamanho do gráfico
    
    # fórmula de Sturges
    bins = 1 + int(np.log2(len(data))) 
    # histograma dos dados
    plt.hist(data, bins=bins, density=True, alpha=0.4, color='gray', label='Histograma')

    # extrair limites do eixo x do histograma
    xmin, xmax = plt.xlim()
    # limitar o gráfico a x>=0
    plt.xlim(0, xmax)

    # Geração do eixo x para curvas de distribuição
    x = np.linspace(xmin, xmax, 1000)
    
    # inicializar as variáveis que irão armazenar melhor distribuição e seus parâmetros
    best_dist = None
    best_pval = -1
    best_params = None
    
    # Testa e plota todas as distribuições
    for dist_name in dist_names:
        try:
            # Obtém o objeto da distribuição do módulo scipy.stats pelo nome (ex: 'norm', 'expon', etc.)
            dist = getattr(stats, dist_name)
            
            # Ajusta a distribuição aos dados, retornando os parâmetros estimados (shape, loc, scale)
            params = dist.fit(data)
            
            # Gera os valores da função densidade de probabilidade (PDF) da distribuição ajustada
            # Note que os dois últimos parâmetros são loc e scale, separados dos "shape params" (se existirem)
            pdf = dist.pdf(x, *params[:-2], loc=params[-2], scale=params[-1])
            
            # Aplica o teste de Kolmogorov-Smirnov entre os dados e a distribuição ajustada
            # O teste retorna um p-valor, indicando o quão bem os dados se ajustam à distribuição
            p_val = stats.kstest(data, dist_name, args=params)[1]
            
            # Se essa distribuição teve o melhor p-valor até agora, armazena como a melhor
            if p_val > best_pval:
                best_dist = dist_name      # nome da melhor distribuição
                best_pval = p_val          # maior p-valor observado
                best_params = params       # parâmetros da melhor distribuição

            # acrescenta ao plt o gráfico da pdf da distribuição em análise
            plt.plot(x, pdf, linewidth=2.0, label=f"{dist_name} (p={p_val:.3f})")

        except Exception as e:
            print(f"Erro ao ajustar {dist_name}: {e}")

    plt.title("Comparação das distribuições ajustadas")
    plt.xlabel(colName)
    plt.ylabel("Densidade")
    mean_val = np.mean(data)
    plt.axvline(mean_val, color='black', linestyle='--', linewidth=1.0, label=f'Média: {mean_val:.2f} h')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.show()

    # Resultado
    if best_dist:
        print(f"\n✅ Melhor ajuste: {best_dist.upper()} com p-valor = {best_pval:.4f}")
        print(f"Parâmetros: {params}")
        return best_dist, best_params
    else:
        print("\n❌ Nenhuma distribuição conseguiu se ajustar adequadamente.")
        return None, None


col = "ETA"
colName = "Intervalo entre chegadas (horas)"
arquivo_xlsx = "ships.xlsx"
sheet_name = "Base Navios Genoa"

# Lê a planilha Excel chamada "ships.xlsx", especificamente a aba "Base Navios Genoa", e armazena os dados em um DataFrame
df = pd.read_excel(arquivo_xlsx, sheet_name=sheet_name)  

# Converte a coluna col (data estimada de chegada) para o formato datetime, considerando que o dia vem antes do mês
df[col] = pd.to_datetime(df[col], dayfirst=True)  

# Ordena os dados por ordem crescente de ETA (chegada dos navios) e reseta os índices do DataFrame
df = df.sort_values(col).reset_index(drop=True)  

# Calcula a diferença de tempo entre cada chegada e a anterior, em segundos e converte para horas
df[colName] = df[col].diff().dt.total_seconds() / 3600  

# Remove NaNs
data = df[colName].dropna().values  
# Remove o primeiro valor nulo (ocorre porque o primeiro navio não tem um anterior para calcular o intervalo) e extrai os valores como array NumPy

# Define a lista de distribuições estatísticas que serão testadas para ajustar aos dados dos intervalos entre chegadas
# ['expon', 'norm', 'gamma', 'lognorm', 'weibull_min', 'beta', 'triang']
distribuicoes = ['expon', 'norm', 'gamma', 'weibull_min']  

# Plot e comparação
best, params = plotHistMultDist(data, distribuicoes, 0.05, colName)  
# Chama uma função (provavelmente definida antes) que plota o histograma dos dados e compara os ajustes das distribuições
# Retorna a melhor distribuição e seus parâmetros, considerando um nível de significância de 5% (0.05)
