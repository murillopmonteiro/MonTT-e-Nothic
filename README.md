# MontRPGTiles — MonTT Maker

A browser-based battle map maker for tabletop RPGs. Everything lives in one file, [`MonTT.html`](MonTT.html): no build step and no dependencies beyond two Google Fonts.

## What it does

- **Grid maps in 5-ft squares** with column/row coordinates (A1, B7…) and a map size readout in feet.
- **Floors**: 11 drawn ground types, plus image textures laid seamlessly across the grid with a per-texture scale.
- **Walls** along grid lines, built from modular wall kits (straights, corners, T-joints, crossings, end caps chosen automatically).
- **Doors and frames**: single and double doors, flip hinge/swing side, optional frames.
- **Props** placed anywhere, off the grid if you like: any rotation, 10–1000% scale, flip, draw order, duplicate, snap-to-grid toggle.
- **Tokens** with sides (hero / foe / ally), creature sizes Tiny→Gargantuan, auto-numbering, and move distance while dragging.
- **Measure** with three diagonal rules (every 5 ft, 5/10 alternating, true distance).
- **Fog of war** with GM and player views.
- **Maps tab**: new map, save in the browser (with previews), open, delete, save/open `.json` files, export PNG.
- Undo/redo, zoom/pan, touch pinch.

## Light Screen and shared tables

[`Light Screen.html`](Light%20Screen.html) is **Light Screen**, a bilingual (PT/EN) DM screen with auto-rolling tables. Both pages load [`lightscreen-core.js`](lightscreen-core.js), which holds the dice roller, the treasure tables and the dungeon-encounter tables. MonTT Maker's dungeon generator uses it to roll each chamber's contents (monster, hazard, obstacle, trap, trick, treasure) and marks them on the map; those marks only show in the GM view. Light Screen also loads [`encounters-data.js`](encounters-data.js), the random-encounter tables by environment. Keep all four files in the same folder.

## Your own asset libraries

Floors, walls, doors and props can be imported from folders on your computer (each subfolder becomes a category). They're stored in the browser's IndexedDB, so they stay in that browser only. The importers understand the common `Name_2x1.png` convention, 200 px per square:

| Library | Pick a folder like | Keeps |
|---|---|---|
| Floors | `Textures` | every JPG/PNG/WebP, resized to 512 or 1024 px |
| Walls | `Structures/Walls_and_Curbs` | `Straight_A/B/C`, `Ending_A`, `Corner_A`, `Joint_A/B`, `Connector_A` per style |
| Doors | `Structures/Doors` | `Door_…_1x1`, `Door_Large_…_2x1`, `Door_Frame_…` (trapdoors and cellar doors go in as props) |
| Props | `Furniture`, `Flora`, `Decor`… | transparent PNG/WebP, footprint from the name |

## Running it locally

Open `MonTT.html` through any static server, for example:

```
py -m http.server 8765
```

then visit <http://localhost:8765/MonTT.html>.

## Nothic, a mesa online

`py nothic.py` sobe a mesa e mostra três links: o do mestre na mesa, o do mestre no MonTT e o dos jogadores (`nothic.html?p=SeuNome`). `--lan` aceita outros PCs da rede e `--teste` roda o autoteste. Para amigos fora de casa, deixe a mesa rodando e abra um túnel em outro terminal com `cloudflared tunnel --url http://localhost:8765` (instale com `winget install Cloudflare.cloudflared`); ele mostra um endereço `https://….trycloudflare.com` que vale enquanto o túnel estiver aberto, e os jogadores entram em `<endereço>/nothic.html?p=Nome`. No MonTT aberto pelo link do mestre, **Enviar ao Nothic** manda o andar atual: a imagem vai na visão de jogador, os tokens viram peças, e a névoa que você pinta depois chega na hora. Na mesa, o mestre clica com o botão direito num token para escolher quem pode movê-lo ou para escondê-lo. Ao lado do mapa ficam o chat (com `/r`, `/gr`, `/w` e `/em`, e dados rolados no servidor) e a iniciativa. Duplo clique no mapa faz um ping e Shift + arrastar mede distâncias para todos. No topo, o mestre liga a luz dinâmica do mapa (dia ou noite): as paredes do MonTT bloqueiam a visão, cada um vê pelos próprios tokens, o mestre abre e fecha portas e pode "ver como" um jogador. O botão ✨ Magia (ou `/fx` no chat) põe no mapa áreas (esfera, cone, cubo, linha), animações e luzes de magia. O painel do lado tem três abas: **Chat**; **Fichas**, com as fichas de D&D 5e (botões de rolar e `@{des_mod}` no chat; arrastar uma ficha para o mapa cria um token com barra de PV ligada a ela); e **Documentos**, onde o mestre cria ou solta arquivos (texto, imagem, PDF), escolhe quem vê e usa **Mostrar aos jogadores** para abrir na tela de todos. Os PDFs são desenhados pelo [pdf.js](https://github.com/mozilla/pdf.js) (Apache-2.0), que fica em `vendor/pdfjs/`. O estado fica em `campanha.json` (que também guarda o segredo do mestre) e as imagens em `uploads/`. Na engrenagem (Configurações), o mestre gerencia **campanhas**: cria, abre, renomeia, duplica, baixa um backup `.json`, importa e apaga; cada uma vira um `campanha-<nome>.json`, todas com o mesmo link do mestre, e abrir outra recarrega a tela de todos. NPCs e inimigos usam **statblocks** (“+ Statblock” na aba Fichas, só o mestre), no modelo do livro dos monstros e do [Tetra-cube](https://tetra-cube.com/dnd/dnd-statblock.html): a aba Editar tem o formulário e a aba Statblock mostra o bloco pronto, onde clicar num atributo, salvaguarda, perícia ou ação rola no chat. Nos textos, `[FOR ATQ]`, `[DES 1D6]`, `[SAB CD]` e `[MON]` viram o acerto, o dano, a CD e o nome curto; o ND define o bônus de proficiência e o XP. **Aliados** têm ficha própria (“+ Aliado”), no mesmo visual: Ataque Padrão e Habilidade Especial dão acertos, a Especial espera uma rodada da iniciativa, a Suprema gasta 3 acertos, a Habilidade de Mundo (desbloqueável) vale 2 vezes por dia fora de combate, cada perícia vale 1 vez por descanso curto (o mestre pode forçar) até o modificador de Inteligência, as habilidades de interlúdio são uma lista livre, e o relacionamento vai de 0 a 5 corações. Tocar no token de um aliado mostra, em cima dele, Padrão, Especial e Suprema para quem é dono da ficha. Onde se escolhe jogador há também **Todos** (dono da ficha ou do token, “Ver como”): um aliado com dono “Todos”, o padrão dos aliados novos, é do grupo inteiro. Na aba Tokens, os modelos se organizam em **pastas** (campo “Pasta” do modelo, ou arraste o modelo para o título de uma pasta). A ferramenta **Selecionar vários** da barra do mestre pega tokens com um retângulo (Shift soma ou tira) e arrastar um deles move o grupo todo. Na engrenagem também fica o **desempenho gráfico** de cada navegador (Alto, Equilibrado ou PC de batata, ou ajuste fino de resolução, luz, animações e vidro). O plano completo está em [`PLANO-VTT.md`](PLANO-VTT.md).

## About `assets/`

The page expects a small set of bundled images in `assets/` (13 brick floors, 6 wall styles, 7 doors, 2 frames). They come from a commercial map-asset pack and **are not included in this repository**. Without them the page still works: those floors show as flat colour and those walls and doors fall back to the drawn style. Put your own copies at the same paths (see the file lists in `MonTT.html`: `TEXTURE_SETS`, `INCLUDED_WALLS`, `DOORSTYLES`) to restore them.
