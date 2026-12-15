# inputFit · script do aluno

Ajusta uma distribuição aos seus dados de entrada (intervalos entre chegadas, tempos de atendimento) e imprime a expressão pronta para colar no AnyLogic.

## Como rodar

```bash
pip install pandas numpy scipy matplotlib openpyxl

# a partir de uma coluna de data/hora (calcula os intervalos entre chegadas):
python inputfit_alunos.py exemplo_chegadas_trens.csv --datahora chegada

# a partir de uma coluna numérica já pronta (ex.: tempo de atendimento):
python inputfit_alunos.py meus_dados.csv --coluna tempo_min
```

Sem argumentos, ele roda na amostra `exemplo_chegadas_trens.csv` (130 chegadas sintéticas). Aceita `.csv` e `.xlsx`. Gera um PNG ao lado do arquivo (ou use `--saida`).

## O que ele faz

1. Calcula os intervalos (se `--datahora`) ou usa a coluna numérica.
2. Ajusta as candidatas: `expon`, `norm`, `gamma`, `weibull_min`, `lognorm`.
3. Testa a aderência por Kolmogorov–Smirnov (p-valor) e escolhe o maior p.
4. Plota histograma (classes de Sturges) + as PDFs ajustadas.
5. Imprime a melhor distribuição, os parâmetros e a **expressão do AnyLogic**.

## Dois avisos honestos

- **A ordem dos parâmetros no AnyLogic varia por distribuição** (ex.: `normal(desvio, média)` põe o desvio primeiro). O script só emite a expressão direta para `expon` e `norm`; para as demais, imprime os parâmetros e manda usar o *Input fitting* do AnyLogic para o bloco exato.
- **Com amostra grande, o KS rejeita quase tudo** (p < 0,05). Isso não quer dizer que não há distribuição; quer dizer que o dado tem mais estrutura (turnos, resoluções, tipos misturados). Olhe o gráfico e o veredito, não só o p.

> A amostra é sintética. Dados reais de cliente não entram neste repositório.
