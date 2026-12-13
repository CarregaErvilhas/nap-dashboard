# OSM de Portugal (`osm-watch.yml` + `osm_pt.py`)

O OSM que o modelo usa vinha só do dump `Todos.json` do
[`avataranedotas/umap_postos`](https://github.com/avataranedotas/umap_postos),
publicado a cada 12 h e com 12–26 h de atraso. A cópia própria troca isso pelos
diffs de replicação do planeta: o OSM de Portugal fica ao minuto no R2 e o
Postos/o olh'o'posto vêem um posto novo em ~1 h. O dump fica como fallback.

## Como corre

`.github/workflows/osm-watch.yml`, a cada 15 min (e à mão):

1. restaura o estado do R2 `entropy-of-the-map` (`osm/state.json.gz` + `osm/osm_pt.json.gz`);
2. sem estado, ou atrasado mais de 24 h de diffs, faz **bootstrap**: descarrega o
   extrato de Portugal do Geofabrik (~410 MB, o mesmo do `refresh.yml`) e lê-o
   com o `scripts/osm_pt.py bootstrap` (pyosmium);
3. senão aplica os diffs de replicação em falta (`scripts/osm_pt.py update`);
4. exporta o JSON da Overpass, calcula o sha256 e grava o estado (dados
   primeiro, estado depois);
5. se o hash mudou desde o último dispatch e passaram 10 min, dispara o
   `refresh.yml` com `osm_only=true` (o debounce fica no estado: uma corrida
   saltada não perde a mudança).

A replicação é `https://planet.openstreetmap.org/replication/minute`. O estado
guarda os elementos com tags de carregamento em Portugal **e** os nós
referenciados pelas ways mantidas, cada um com a sua `version`: aplicar um diff
duas vezes não muda nada, e um `delete` (que vem sem tags) é casado por id.

## Como o refresh o consome

O job `osm` do `refresh.yml` descarrega `osm/osm_pt.json.gz` do R2 e entrega-o
como artifact `osm-pt`; o job `refresh` põe-no em
`data/umap_cache/todos.json` (o mesmo ficheiro que o `osm_umap.py`,
`osm_planned.py`, `osm_tags.py`, `station_areas.py` e o `ohmigo_dataset.py` já
leem) e o `osm_umap.py` deixa de ir buscar o dump. O `refresh` nunca recebe o
token do bucket: só o `osm` (ler) e o `osm-watch.yml` (ler e escrever) o têm.

A variável do repo `OSM_SOURCE=alexandre` força o dump do `umap_postos` (kill
switch, sem merge).

O build horário (`osm_only`, cron `37 * * * *`) só publica o modelo no R2 quando
o conteúdo mudou: o `publish_r2` compara o sha256 do `chargers.json` sem o
`generatedAt` com o do ponteiro `chargers.published.json`. O mesmo decide o
deploy do Pages (`site.published.json`) e o dispatch do import do olh'o'posto
(job `oop`, com a App `DISPATCH_APP_CLIENT_ID`/`DISPATCH_APP_PRIVATE_KEY`; sem
ela, o cron do `import-stations.yml` importa em até 2 h).

Se o `pages.yml` falhar depois de o ponteiro do site já ter sido gravado, nenhum
conteúdo novo volta a disparar o deploy: uma corrida manual com `force` (ou um
push para a `main`) republica.

## Área de Portugal

O filtro é `assets/pt_area.json`, o polígono de recorte do Geofabrik
(`https://download.geofabrik.de/europe/portugal.poly`, convertido uma vez). É o
mesmo polígono com que o PBF é cortado, por isso o bootstrap e os diffs usam
exatamente o mesmo critério. Cobre a costa e os pontões (que a CAOP deixa de
fora), cobre Portugal e não apanha Vigo, Badajoz nem Huelva.

Não usar o `assets/pt_outline.json`: é o desenho do mapa, feito de anéis de
concelho decimados, e muitos ficaram degenerados (2 pontos) com a simplificação
de 400 m, por isso dá falsos negativos em postos reais.

## R2 `entropy-of-the-map` e segredos

Bucket privado, só para a cópia do OSM, com token próprio (um problema aqui não
toca nos ficheiros públicos do `proximacentauri`):

| Objeto | Conteúdo |
| --- | --- |
| `osm/state.json.gz` | sequência, timestamp, hash do export, último dispatch e contagens |
| `osm/osm_pt.json.gz` | o export (JSON da Overpass, ~11 MB, ~1 MB gzip) |

- Secrets `ENTROPY_R2_ACCESS_KEY_ID` / `ENTROPY_R2_SECRET_ACCESS_KEY`: token R2 com Object Read & Write **só neste bucket** (no repo `nap-dashboard`).
- Variable `R2_ACCOUNT_ID`: a conta (a mesma dos outros buckets).

## À mão

```bash
# a partir do extrato do Geofabrik (data/geofabrik/portugal.osm.pbf)
python scripts/osm_pt.py --state data/osm/state.json bootstrap --pbf data/geofabrik/portugal.osm.pbf
python scripts/osm_pt.py --state data/osm/state.json update
python scripts/osm_pt.py --state data/osm/state.json export --out data/umap_cache/todos.json
python scripts/osm_pt.py --state data/osm/state.json status
```

O `bootstrap` precisa do `osmium` (está nas `requirements.txt`); o `update`,
`export` e `status` são stdlib.

## Quando falha

- Uma falha abre (ou reutiliza) uma issue "OSM PT failed"; o `refresh` continua com a última cópia boa.
- Atraso de mais de 2 h: `::warning::` no log e a idade aparece no `healthz` do R2 `proximacentauri` pelo ponteiro da publicação.
- Replicação em baixo: o estado fica como está e as corridas seguintes não fazem bootstrap só porque o planeta parou (o bootstrap é decidido pelo atraso em diffs, não pelo relógio).
- O dump do Alexandre continua no `refresh.yml` como fallback (`OSM_SOURCE=alexandre`).
