# Mapa Rail Library — capítulo 9 ↔ modelos AnyLogic ↔ projeto Porto Norte

Cruzamento entre o capítulo **9. Rails and trains** (*The Big Book of Simulation Modeling*, Borshchev/AnyLogic), os **modelos de exemplo instalados** do AnyLogic 8.9 e as **fatias do projeto** do curso (pátio herói: Itaguaí). Serve de roteiro para montar as aulas do Dia 1 e escolher o que demonstrar.

## Exemplos do capítulo 9 → conceito → fatia do projeto

| Exemplo (cap. 9) | Figuras | Conceito-chave | Fatia Porto Norte |
|---|---|---|---|
| **9.1 Train stop** | 9.11–9.15 | Topologia mínima; `TrainSource → TrainMoveTo → TrainDispose`; tipos de vagão; 3D | Fatia 1 · Malha (1 trem circula) |
| **9.2 Movimento seguro** | 9.16–9.20 | Prevenção de colisão (reserva de track, `SelectOutput`), desaceleração | Fatia 2 · Operação |
| **9.3 Pátio de classificação** | 9.21–9.26 | `TrainCouple`/`TrainDecouple`, manobra de locomotiva, Stat de permanência | Fatia 2 · Operação (virador/manobra) |
| **9.4 Airport shuttle** | 9.27–9.30 | Integração com Pedestrian Library (embarque/desembarque) | *(fora do escopo de carga — opcional/curiosidade)* |
| **9.5 Rail yard por código** | 9.31 | Criar tracks/switches programaticamente (`RailwayTrack` API) | Fatia 1 · Malha (exercício "por código") |

## Topologia (9.1 do capítulo) → o que ensinar

| Figura | Tema | Onde entra |
|---|---|---|
| 9.2 | Switch: 3 ends, 2 ângulos obtusos | Import Itaguaí → validar switches |
| 9.3–9.6 | Desenhar track, curvar/retificar segmentos | Ajuste pós-import do DXF |
| 9.7 | Trens no track em runtime | — |
| 9.8–9.9 | Estados do switch (`RailwaySwitch`) | Reserva/roteamento |
| 9.10 | `PositionOnTrack` | Parada em ponto exato (virador, silo) |
| — | Conversão **shapefile/CAD → space markup** | **Nosso fluxo OSM → DXF → track (Itaguaí)** |

## Modelos de exemplo instalados (AnyLogic 8.9) → uso no curso

| Modelo | Pasta | Papel na aula |
|---|---|---|
| **Hump Yard** | `models/Hump Yard` | Referência de estrutura de pátio (base do esboço do curso) |
| **Classification Yard** | `models/Classification Yard` | Classificação completa (espelha Exemplo 9.3) |
| **Grain Terminal** | `models/Grain Terminal` | Terminal graneleiro — tema do Porto Norte |
| **Train Unloading** | `models/Train Unloading` | Descarga/virador |
| **Railway Station** | `models/Railway Station` | Topologia + passageiros (Exemplo 9.4) |
| **Subway Platform** | `models/Subway Platform` | — (referência de plataforma) |
| **Level Junction** | `models/Level Junction` | Cruzamentos em nível (segurança) |
| **TrainEnter / TrainExit** | `basicmodels` | Entrada/saída de trens entre agentes |
| **Railway Track Reservation** | `basicmodels` | Reserva de linha (Exemplo 9.2, versão moderna) |
| **Blocking Railway Tracks** | `basicmodels` | Bloqueio de tracks (quebras/manutenção — Dia 2) |
| **Create Rail Yard by Code** | `basicmodels` | Malha por código (Exemplo 9.5) |
| **Create Trains from Database** | `basicmodels` | Geração a partir de dados (Dia 2 / dados sujos) |

## Sequência didática sugerida (Dia 1)

1. **Topologia & import** — 9.1 do capítulo + conversão shapefile/CAD → import do DXF de **Itaguaí** (layers) → track; validar switches (fig 9.2) e ajustar curvas (9.3–9.6).
2. **Primeira circulação** — Exemplo 9.1 (Train stop) sobre a malha de Itaguaí: `TrainSource/MoveTo/Dispose`, tipos de vagão, 3D.
3. **Movimento seguro** — Exemplo 9.2 + modelo *Railway Track Reservation*: evitar colisão na garganta.
4. **Manobra/classificação** — Exemplo 9.3 + *Classification Yard*: couple/decouple, locomotiva, Stat.

> Atribuição: figuras e exemplos são da AnyLogic (*Big Book of Simulation Modeling*, cap. 9). Uso didático em treinamento conduzido por parceiro (Genoa × AnyLogic Brasil).
