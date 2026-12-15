# Workshop · Pátios Ferroviários no AnyLogic

Treinamento avançado de 3 dias (24h), presencial na Genoa, turma fechada de até 6 participantes. Público: modeladores de operações ferroviárias de carga (VLI, Rumo, Vale, MRS). Em parceria com a AnyLogic Brasil.

**Metodologia PBL:** no Dia 1 os alunos recebem o projeto do "Terminal Porto Norte" (pátio herói: **Itaguaí**, importado do OpenStreetMap). Ao longo dos 3 dias constroem o modelo em fatias que sobem para o AnyLogic Cloud, e no Dia 3 apresentam o resultado rodando na nuvem. Três imprevistos ("curveballs") entram de propósito: dados sujos (Dia 1/2), segundo produto (Dia 2) e meta de desempenho (Dia 3).

## Programa e aulas

As aulas são páginas HTML no padrão da casa (navegação, modo aula/documento, impressão). Abrir em `pt_br/`.

### Visão geral
- [Estrutura do curso](pt_br/estrutura_curso.html) · panorama dos 3 dias, projeto e curveballs, com índice clicável das aulas.
- [Mapa do curso (aluno)](pt_br/mapa_do_curso.html) · handout de uma página com os 13 passos dos 3 dias (HTML + PDF).
- [Folha de exercícios do aluno](pt_br/folha_exercicios.html) · os 3 dias num único arquivo (objetivo + dica + "pronto quando"; PDF ao lado).

### Dia 1 · Fundação
1. [Estruturando o projeto](pt_br/aula_planejando_projeto.html) · escopo, agentes, bloco × código, dados, build em fatias.
2. [GitHub e controle de versões](pt_br/aula_github.html) · setup do repositório, branches/commits/merge, Git no AnyLogic.
3. [Construindo a malha](pt_br/aula_construindo_malha.html) · topologia, switches, Position on Track, import de Itaguaí (e do Porto de Santos).
4. [Lógica de operação](pt_br/aula_logica_operacao.html) · Exemplos 9.1–9.3: train stop, movimento seguro, classificação.

### Dia 2 · Complexidade
5. [Java para AnyLogic](pt_br/aula_java.html) · tipos, sintaxe, métodos e classes (a língua embaixo dos blocos).
6. [Estruturas de dados (Collections)](pt_br/aula_collections.html) · listas, conjuntos e mapas; a Collection do AnyLogic.
7. [Conflitos, quebras e manutenções](pt_br/aula_conflitos_quebras.html) · falhas, bloqueio de tracks, desvio sob reserva.
8. [Dados: banco, JSON e dados sujos](pt_br/aula_dados.html) · Create Trains from Database, arquivo sujo (curveball 1).
9. [Dashboard, classe Stat e Parameters Variation](pt_br/aula_dashboard_stat.html) · KPIs por código, varredura de cenários.
10. [Biblioteca Java, 3D e virador](pt_br/aula_biblioteca_java_3d.html) · empacotar .jar, 3D, segundo produto (curveball 2).

### Dia 3 · Entrega
11. [Codificação avançada e desempenho](pt_br/aula_desempenho.html) · achar gargalo, refatorar, varredura a tempo (curveball 3).
12. [Integração Python e IA](pt_br/aula_python_ia.html) · análise externa, otimização, IA sem hype.
13. [Apresentação final na nuvem](pt_br/aula_apresentacao_final.html) · roteiro, avaliação PBL, encerramento.

## Materiais de apoio
- [Exercícios do Dia 1](exercicios_dia1.md) · ordem + arquitetura do `.alp` único e o passo a passo por exercício (guia do facilitador).
- [Folha de exercícios do aluno](pt_br/folha_exercicios.html) · handout imprimível (objetivo + dica + "pronto quando"); PDF ao lado.
- `projeto/modelos_base/` · os seis `.alp` de exemplo da AnyLogic (Rail_Handbook, Enter/Exit, from Database, Blocking, Unloading, Level Junction).
- `projeto/inputfit/` · **script pronto do aluno** (`inputfit_alunos.py`) para ajustar distribuições aos dados de entrada (scipy + teste KS, com a expressão do AnyLogic), + amostra sintética e LEIA-ME. Baseado na ferramenta Genoa `inputfit`.
- [Mapa Rail Library](mapa_rail_library.md) · cruza os exemplos do cap. 9 com os modelos instalados e as fatias do projeto.
- `projeto/cad_fonte/` · DXFs do pátio (Itaguaí herói em layers; Porto de Santos em layers, para a turma local; Tubarão como exemplo rico; outros candidatos).
- `img/anylogic_cap9/` · banco de figuras do cap. 9 (Rails and trains), uso didático com atribuição à AnyLogic.
- `img/` · diagramas autorais em PT-BR (switch, Position on Track, movimento seguro) e as figuras do livro MSED.
- `divulgacao/` · landing page, whitepaper, EventBrite e e-mail de divulgação.

## Projeto do aluno (fio condutor)
O livro-texto *Modelagem e Simulação de Eventos Discretos* (5ª ed.) é fornecido via voucher. Cada aluno entrega, ao fim, o modelo de Itaguaí publicado na nuvem, o repositório Git do projeto e a apresentação de resultados.


## Entregue por fora do repositório
Material protegido não entra no Git (por direitos autorais e tamanho) e é passado à turma por canal próprio da Genoa:
- *Big Book of Simulation Modeling*, cap. 9 (AnyLogic) — PDF de referência.
- *Modelagem e Simulação de Eventos Discretos* (5ª ed.) — via voucher.
- Dados reais de clientes (ex.: Rumo) — confidenciais, nunca versionados; as aulas usam amostra sintética.

## Fontes
- AnyLogic Rail Library: Big Book of Simulation Modeling, cap. 9 (Borshchev). Figuras da AnyLogic, uso didático em treinamento conduzido por parceiro.
- Malha: OpenStreetMap (ODbL), convertida para DXF pela Genoa.
