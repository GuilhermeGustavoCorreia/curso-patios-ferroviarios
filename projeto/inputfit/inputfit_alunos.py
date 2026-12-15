#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
inputFit (versão do aluno) — ajusta uma distribuição aos seus dados de entrada.

Duas formas de usar:
  1) a partir de uma coluna de DATA/HORA -> calcula os intervalos entre chegadas:
       python inputfit_alunos.py exemplo_chegadas_trens.csv --datahora chegada
  2) a partir de uma coluna numérica já pronta (ex.: tempos de atendimento):
       python inputfit_alunos.py meus_dados.csv --coluna tempo_min

Aceita .csv e .xlsx. Gera um gráfico e imprime a melhor distribuição,
com a expressão para colar no AnyLogic.

Precisa de: pandas, numpy, scipy, matplotlib (e openpyxl para .xlsx).
"""
import argparse, os, sys
import numpy as np, pandas as pd
import scipy.stats as stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CANDIDATAS = ["expon", "norm", "gamma", "weibull_min", "lognorm"]
CORES = {"expon":"#c62828","norm":"#1565c0","gamma":"#2e7d32","weibull_min":"#7b2cbf","lognorm":"#D4A23C"}

def carregar(caminho, datahora, coluna):
    ext = os.path.splitext(caminho)[1].lower()
    df = pd.read_excel(caminho) if ext in (".xlsx", ".xls") else pd.read_csv(caminho)
    if datahora:
        t = pd.to_datetime(df[datahora], dayfirst=True)
        t = t.sort_values().reset_index(drop=True)
        # intervalos entre chegadas sucessivas, em horas
        dados = t.diff().dt.total_seconds().div(3600).dropna().values
        rotulo = "Intervalo entre chegadas (horas)"
    elif coluna:
        dados = pd.to_numeric(df[coluna], errors="coerce").dropna().values
        rotulo = coluna
    else:
        sys.exit("Escolha --datahora COL (p/ intervalos) ou --coluna COL (numérica).")
    return np.asarray(dados, float), rotulo

def ajustar(dados):
    melhor = (None, -1.0, None)
    res = []
    for nome in CANDIDATAS:
        try:
            dist = getattr(stats, nome)
            par = dist.fit(dados)
            p = stats.kstest(dados, nome, args=par)[1]   # teste de aderência (Kolmogorov-Smirnov)
            res.append((nome, p, par))
            if p > melhor[1]:
                melhor = (nome, p, par)
        except Exception as e:
            print(f"(não ajustou {nome}: {e})")
    return melhor, res

def expr_anylogic(nome, par, media):
    """Expressão pronta p/ o AnyLogic. Atenção: a ordem dos parâmetros do AnyLogic
    varia por distribuição — por isso só emitimos as duas mais diretas."""
    if nome == "expon":
        loc, escala = par[-2], par[-1]
        base = f"exponential({1.0/escala:.6f})"           # taxa = 1/média
        return (base if abs(loc) < 1e-9 else f"{loc:.4f} + {base}") + f"   // média = {escala:.3f}"
    if nome == "norm":
        media_, desvio = par[-2], par[-1]
        # No AnyLogic o DESVIO vem primeiro: normal(desvio, média)
        return f"normal({desvio:.4f}, {media_:.4f})"
    # demais: não chutar a ordem dos parâmetros
    return (f"parâmetros scipy = {tuple(round(x,4) for x in par)}\n"
            f"       Use o Input fitting do AnyLogic para o bloco exato desta distribuição.")

def plot(dados, rotulo, res, melhor, saida):
    plt.figure(figsize=(11, 6.2))
    bins = 1 + int(np.log2(len(dados)))                   # fórmula de Sturges
    plt.hist(dados, bins=bins, density=True, alpha=0.4, color="gray", label="Histograma (dados)")
    xmax = plt.xlim()[1]; plt.xlim(0, xmax)
    x = np.linspace(0, xmax, 1000)
    topo = plt.ylim()[1]
    for nome, p, par in res:
        pdf = getattr(stats, nome).pdf(x, *par[:-2], loc=par[-2], scale=par[-1])
        plt.plot(x, pdf, lw=2.2, color=CORES.get(nome, "#444"), label=f"{nome} (p={p:.3f})")
    plt.ylim(0, topo)                                     # evita que o pico de gamma/weibull estoure a escala
    plt.axvline(np.mean(dados), color="black", ls="--", lw=1, label=f"Média: {np.mean(dados):.2f}")
    plt.title(f"inputFit · melhor ajuste: {melhor[0]} (p={melhor[1]:.3f})")
    plt.xlabel(rotulo); plt.ylabel("Densidade"); plt.legend(); plt.grid(alpha=.3); plt.tight_layout()
    plt.savefig(saida, dpi=130)
    print("Gráfico salvo em:", saida)

def main():
    ap = argparse.ArgumentParser(description="inputFit — ajuste de distribuição aos dados de entrada")
    ap.add_argument("arquivo", nargs="?", default="exemplo_chegadas_trens.csv")
    ap.add_argument("--datahora", help="coluna de data/hora -> calcula intervalos entre chegadas")
    ap.add_argument("--coluna", help="coluna numérica já pronta para ajustar")
    ap.add_argument("--saida", help="caminho do PNG (default: ao lado do arquivo)")
    a = ap.parse_args()
    if not a.datahora and not a.coluna:
        a.datahora = "chegada"                            # default p/ a amostra do curso
    dados, rotulo = carregar(a.arquivo, a.datahora, a.coluna)
    if len(dados) < 10:
        print("Atenção: menos de 10 observações; o ajuste não é confiável.")
    melhor, res = ajustar(dados)
    saida = a.saida or os.path.splitext(a.arquivo)[0] + "_ajuste.png"
    plot(dados, rotulo, res, melhor, saida)
    print(f"\nn = {len(dados)}   média = {np.mean(dados):.3f}")
    print("Ranking por p-valor (KS):")
    for nome, p, _ in sorted(res, key=lambda r: -r[1]):
        print(f"   {nome:<12} p = {p:.4f}")
    nome, p, par = melhor
    print(f"\n>> Melhor: {nome.upper()}  (p = {p:.4f})")
    if p < 0.05:
        print("   ATENÇÃO: nenhuma candidata passou no teste (p < 0,05).")
        print("   Com amostra grande o KS rejeita quase tudo; olhe o gráfico e o veredito,")
        print("   não só o p. Pode ser dado misturado (resoluções/turnos diferentes).")
    print("   AnyLogic:", expr_anylogic(nome, par, np.mean(dados)))

if __name__ == "__main__":
    main()
