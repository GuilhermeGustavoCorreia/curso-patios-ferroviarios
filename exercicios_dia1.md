# Dia 1 · Exercícios da Rail Library num único `.alp`

Plano para montar os exercícios do Dia 1 a partir de modelos de exemplo da AnyLogic, **todos no mesmo arquivo**, no espírito do `Rail_Handbook.alp`. Como o agente **Train** (e **RailCar**) já está pronto e é o mesmo em todos os exemplos, construir as demais opções no mesmo projeto fica muito mais rápido.

Modelos-fonte versionados em [`projeto/modelos_base/`](projeto/modelos_base).

## A ideia de arquitetura: um `.alp`, agentes compartilhados

```
Exercicios_Ferrovias.alp
├── Train          ← CONSTRUÍDO PELO ALUNO (Atividade 1), COMPARTILHADO
├── RailCar        ← CONSTRUÍDO PELO ALUNO (Atividade 1), COMPARTILHADO
├── Indice         ← agente "menu": botões que abrem cada exercício
├── Ex1_EnterExit        (+ Simulation)
├── Ex2_TrainStop        (+ Simulation)
├── Ex3_Classificacao    (+ Simulation)
├── Ex4_LevelJunction    (+ Simulation)
├── Ex5_FromDatabase     (+ Simulation)
├── Ex6_BlockingTracks   (+ Simulation)
└── Ex7_Unloading        (+ Simulation)
```

- **Train / RailCar**: a **primeira atividade do aluno** é construí-los (Train Type, Rail Car Type, animação do vagão). Depois de prontos, são reutilizados por todos os exercícios. Constrói uma vez, usa em tudo — e, ao construir, o aluno entende o que está reusando.
- **Um agente top-level por exercício** (um "Main" por exercício), com a sua malha, o seu fluxograma e o seu experimento `Simulation`.
- **Índice**: um agente com botões (como o Handbook faz) para abrir cada exercício sem procurar na árvore do projeto.
- **Banco de dados**: manter uma tabela por exercício que precise (Ex5), ou um banco único com uma tabela por exercício.

### Como montar na prática (facilitador)
1. Começar num `.alp` **novo**. **Atividade 1 do aluno:** criar os agentes `Train` (Train Type) e `RailCar` (Rail Car Type), com a animação do vagão. O `Rail_Handbook.alp` serve de gabarito/referência, mas quem constrói é o aluno.
2. Para cada exercício seguinte, **copiar o agente `Main` do modelo-fonte** e colar no projeto como `ExN_...`, reaproveitando o `Train`/`RailCar` que o aluno construiu (resolver as referências para os agentes compartilhados).
3. Criar um `Simulation` apontando para cada `ExN`.
4. Montar o agente `Indice` com um botão por exercício.

## A ordem dos exercícios (simples → rico)

Cada exercício reusa o `Train` e acrescenta **uma** ideia nova. A ordem sobe em complexidade e prepara o projeto Porto Norte.

| # | Exercício | Modelo-fonte | Ideia nova | Amarra com |
|---|---|---|---|---|
| **0** | **Criar Train e RailCar** (1ª atividade do aluno) | `Rail_Handbook` (gabarito) | Train Type, Rail Car Type, animação do vagão | aula *Lógica de operação* (Locomotiva e vagões) |
| 1 | **Entrar e sair** | `TrainExit and TrainEnter.alp` | mover um trem entre redes/agentes com `TrainEnter`/`TrainExit` | aula *Construindo a malha* |
| 2 | **Train stop** | `Rail_Handbook` (seção básica) | `TrainSource → TrainMoveTo → TrainDispose`; tipos de trem/vagão | aula *Lógica de operação* (Ex. 9.1) |
| 3 | **Classificação** | `Rail_Handbook` (couple/decouple) | `TrainCouple`/`TrainDecouple`, manobra de locomotiva | aula *Lógica de operação* (Ex. 9.3) |
| 4 | **Cruzamento em nível** | `Level Junction.alp` | movimento seguro, reserva de rota, `MovementManager` | aula *Lógica de operação* (Ex. 9.2) |
| 5 | **Trens por banco de dados** | `Create Trains from Database.alp` | gerar chegadas a partir de uma tabela | aula *Dados* (Dia 2) |
| 6 | **Bloqueio de via** | `Blocking Railway Tracks.alp` | bloquear um track p/ manutenção; desvio | aula *Conflitos e quebras* (Dia 2) |
| 7 | **Descarga** | `Train Unloading.alp` | descarga + fila + caminhões (operação de terminal) | projeto Porto Norte |

**Núcleo do Dia 1:** a **Atividade 1** (construir Train/RailCar) + exercícios **1 a 4** (mover, gerar, classificar, cruzar com segurança). São a base da operação que o projeto vai precisar, e tudo reusa o Train que o aluno fez na Atividade 1.

**Ponte para o Dia 2:** exercícios **5 a 7** podem ser um "tour" no fim do Dia 1 (mostrar o que dá para fazer) e são retomados em profundidade no Dia 2 (dados, quebras) e no projeto (descarga no terminal).

## Caracterização dos modelos-fonte (o que há em cada um)

| Modelo | Tamanho | Agentes | Destaque |
|---|---|---|---|
| `Rail_Handbook.alp` | 687 KB | Main, **Train**, **RailCar**, MaintenanceShed | base completa: couple/decouple, manutenção, 65 MoveTo |
| `TrainExit and TrainEnter.alp` | 52 KB | Main | o mais simples: Enter×10 / Exit×10 entre redes |
| `Create Trains from Database.alp` | 77 KB | Main, Train, RailCar | geração dirigida por tabela |
| `Blocking Railway Tracks.alp` | 97 KB | Main, Train, RailCar | bloqueio de tracks |
| `Level Junction.alp` | 221 KB | Main, Train, RailCar, **MovementManager** | cruzamento + gestor de movimento |
| `Train Unloading.alp` | 274 KB | Main, Train, RailCar, **Container**, **Truck** | descarga + material handling |

## Observações
- Os seis modelos usam o **mesmo** `Train`/`RailCar` da Rail Library, por isso o que o aluno constrói na **Atividade 1** serve a todos os exercícios do `.alp`. O `Rail_Handbook` fica como gabarito.
- O `Train Unloading` traz agentes extras (Container, Truck): ao importar, trazer também esses agentes.
- O `Level Junction` traz o `MovementManager`: idem.
- Este plano é o roteiro; a montagem do `.alp` é feita no AnyLogic (não dá para gerar o `.alp` por fora com fidelidade). Os modelos-fonte estão em `projeto/modelos_base/` para copiar/colar os agentes.

---

## Passo a passo por exercício (guia do facilitador)

Cada bloco traz **objetivo**, **o que montar** e **resultado esperado**. Todos (exceto a Atividade 1) começam reusando o `Train`/`RailCar` que o aluno construiu.

### Atividade 1 · Criar Train e RailCar
- **Objetivo:** construir os agentes base, reutilizáveis em tudo.
- **Montar:**
  1. **Rail Car Type** (`RailCar`): dimensões do vagão, offset de acoplamento, animação 2D/3D (usar os modelos 3D prontos da paleta).
  2. **Train Type** (`Train`): a composição, formada por vagões do seu Rail Car Type, mais a locomotiva.
- **Resultado:** `Train` e `RailCar` prontos e compartilhados no `.alp`. Gabarito: `Rail_Handbook`.

### Exercício 1 · Entrar e sair (fonte: TrainExit and TrainEnter)
- **Objetivo:** mover um trem entre duas redes/agentes.
- **Montar:** duas redes de `RailwayTrack`; `TrainSource` → `TrainMoveTo` → `TrainExit` (sai de uma rede) → `TrainEnter` (entra na outra) → `TrainMoveTo` → `TrainDispose`.
- **Resultado:** o trem transita de uma rede para a outra sem sumir no meio.

### Exercício 2 · Train stop (fonte: Rail_Handbook, seção básica)
- **Objetivo:** o ciclo mínimo da operação.
- **Montar:** `TrainSource` → `TrainMoveTo` → `TrainDispose`; um `Position on Track` marcando o destino.
- **Resultado:** 1 trem chega, percorre a via e é eliminado. Base de tudo.

### Exercício 3 · Classificação (fonte: Rail_Handbook, couple/decouple)
- **Objetivo:** desacoplar grupos de vagões e recompor, com manobra da locomotiva.
- **Montar:** `TrainDecouple` → `TrainMoveTo` (loco leva o grupo) → `TrainCouple`; `Position on Track` nas vias de destino.
- **Resultado:** a loco separa um grupo, leva à via certa e recompõe a composição de saída.

### Exercício 4 · Cruzamento em nível (fonte: Level Junction)
- **Objetivo:** movimento seguro onde rotas se cruzam.
- **Montar:** `RailwayTrack`s que se cruzam; reserva de rota; `SelectOutput`/condição sobre o estado da via; o agente `MovementManager` (vem do modelo-fonte).
- **Resultado:** dois trens passam pelo cruzamento sem colisão.

### Exercício 5 · Trens por banco de dados (fonte: Create Trains from Database)
- **Objetivo:** gerar chegadas a partir de uma tabela.
- **Montar:** tabela no banco interno (horário, produto, nº de vagões); `TrainSource` no modo de chegadas a partir do banco/`inject`.
- **Resultado:** as chegadas seguem a tabela, não uma taxa fixa. (Prepara o Dia 2 e o arquivo sujo.)

### Exercício 6 · Bloqueio de via (fonte: Blocking Railway Tracks)
- **Objetivo:** tirar um track de operação para manutenção e desviar.
- **Montar:** `track.block()` no início da janela e `false` no fim; um evento de manutenção; a reserva de rota evitando o track bloqueado.
- **Resultado:** a via fica bloqueada por um período; os trens esperam ou desviam, sem colidir.

### Exercício 7 · Descarga (fonte: Train Unloading)
- **Objetivo:** descarregar e integrar com material handling.
- **Montar:** `TrainMoveTo` ao ponto de descarga; `Queue`/`Service` da operação; agentes `Container` e `Truck` (vêm do modelo-fonte); `SelectOutput` do fluxo de carga.
- **Resultado:** o trem descarrega e a carga segue por caminhão. É a operação de terminal mais próxima do Porto Norte.

> Núcleo do Dia 1: **Atividade 1 + Ex. 1–4**. Ex. 5–7 como tour no fim do dia, retomados no Dia 2 e no projeto.
