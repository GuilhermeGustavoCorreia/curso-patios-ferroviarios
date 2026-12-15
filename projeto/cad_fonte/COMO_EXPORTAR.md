# Como exportar o pátio do OpenStreetMap → cair aqui

Coloque o arquivo exportado (`.geojson`, `.json` ou `.shp`) **nesta pasta**
(`ferrovias/projeto/cad_fonte/`) e avise o Claude. Ele roda o conversor
`osm_to_dxf.py` e gera o `.dxf` + um `_preview.png` para conferência.

## Opção A — overpass-turbo (mais rápida, sem instalar nada)

1. Abra https://overpass-turbo.eu
2. No mapa, navegue até o pátio (busca: "Porto de Santos" ou "Porto de Paranaguá").
   Enquadre **só a área do pátio** — quanto mais justo, menos lixo para limpar.
3. Cole a consulta abaixo e clique **Run**:

   ```
   [out:json][timeout:90];
   way["railway"]({{bbox}});
   out geom;
   ```

4. Menu **Export → download/copy as GeoJSON**. Salve o `.geojson` nesta pasta.

> `{{bbox}}` usa o retângulo visível no mapa. Para pegar tudo, dê zoom até o
> pátio inteiro aparecer antes de rodar.

## Opção B — QGIS (QuickOSM)

1. Plugin **QuickOSM** → chave `railway` (sem valor) → "na extensão do mapa".
2. Rode, depois **exporte a camada de linhas** como Shapefile **ou** GeoJSON
   nesta pasta. (Se for shapefile, traga junto os `.shp/.shx/.dbf/.prj`.)

## O que o conversor faz

- Filtra as ferrovias (`railway=rail|siding|spur|yard|...`).
- Reprojeta lon/lat → UTM (metros) e recentra o canto SW em (0,0).
- Escreve um **DXF** com uma *layer* por tipo de via (para importar no
  AnyLogic e converter para Rail Track).
- Gera `*_preview.png` e um relatório (nº de vias, extensão em metros, km por tipo).

## Santos ou Paranaguá?

Pode exportar **um ou os dois** — a gente olha os previews e escolhe o que tem a
topologia mais didática (feixe de recepção + manobra + laço/ramais para o cais).
