# Mods: como mexer no Nothic e no MonTT

Não tem build nem dependência: edite o arquivo, salve e recarregue a página (F5). Mudou o `nothic.py`? Desligue e ligue a mesa no painel.

## Onde fica cada coisa

| Arquivo | O que é |
|---|---|
| `Nothic.pyw` | Painel: dois cliques liga a mesa e o túnel e mostra os links. |
| `nothic.py` | Servidor da mesa (Python puro, só biblioteca padrão). Guarda o estado, rola os dados e decide quem pode o quê. |
| `nothic.html` | A mesa no navegador: CSS no topo, HTML no meio e um `<script>` com todo o resto. |
| `nothic-luz.js` | Luz dinâmica (o que cada token enxerga). |
| `MonTT.html` | Editor de mapas. **Enviar ao Nothic** manda o mapa para a mesa. |
| `Light Screen.html`, `lightscreen-core.js`, `encounters-data.js` | Escudo do mestre e tabelas de D&D (tesouro, masmorra, encontros). |
| `starter/` | Starter Pack: `statblocks.json`, `magias.json` e imagens. |
| `campanha*.json`, `uploads/` | Dados da sua mesa. Não são código e **não vão para o GitHub**. |

Dentro dos arquivos, cada parte começa com um título `/* ---- nome ---- */` (no Python, `# ---- nome`). No VS Code, o painel **Outline** e o `Ctrl+Shift+O` listam as funções para pular direto.

## Trocar de sistema (sair do D&D)

Tudo que é regra de D&D está marcado com o comentário **`REGRA D&D`**. Busque por ele em todos os arquivos (`Ctrl+Shift+F` no VS Code):

- **Ficha, perícias, atributos:** em `nothic.html`, `PERICIAS`, `modDe`/`profDe` e a seção "ficha de D&D 5e".
- **Condições:** `CONDICOES` (lista oficial), `OUTRAS` (de magia e classe) e `MARCAS` (ícone e família de cor de cada uma).
- **Statblock:** ND, XP e proficiência pelo ND.
- **Aliados:** regra da casa, por cima do 5e.
- **Rolagens:** o que cada botão da ficha rola, vantagem e desvantagem, iniciativa (`1d20 + mod`).
- **Distâncias e tamanhos:** 5 ft por quadrado, regras de diagonal, Tiny a Gargantuan (no MonTT).
- **Servidor (`nothic.py`):** `valor()` calcula `@{des_mod}` e `@{prof}` no chat. **Ele tem que fazer a mesma conta que `modDe`/`profDe` no `nothic.html`**, senão a ficha mostra um número e o chat rola outro.

O que **não** é regra e serve para qualquer sistema: mapa, névoa, luz, portas, tokens, chat, dados (`/r 3d6+2`, `kh`/`kl`), documentos, campanhas e efeitos visuais.

Os arquivos inteiramente de D&D (Light Screen, tabelas, `starter/`) podem ser trocados ou removidos. O Nothic funciona sem eles.

## Receitas comuns

**Nova condição:** ponha o nome em `CONDICOES` ou `OUTRAS` (com a descrição), e em `MARCAS` com a família (`sentido`, `mente`, `corpo`, `fora`, `veneno`, `exaustao`, `outro`) e o desenho do ícone (SVG 24×24, só traço). Se ela tiver visual no token, veja o bloco "efeitos cosméticos" no CSS do `nothic.html` e o `render()`, onde Ilusão e Fúria ligam as classes `c-ilusao` e `.aura`.

**Novo efeito de magia:** acrescente uma receita em `FXR` (`nothic.html`; os campos estão explicados no comentário acima dele) **e** o mesmo nome em `MAGIAS` no `nothic.py`. O servidor recusa efeito que não estiver na lista.

**Mudar quem pode fazer o quê:** só no servidor, em `permitir()` e `visivel()` do `nothic.py`. Esconder um botão no navegador não protege nada.

## Testar

```
py nothic.py --teste
```

Roda o autoteste do servidor (dados, permissões, campanhas). Depois abra a mesa pelo painel e teste no navegador. Abrir o link do mestre e o de um jogador em abas diferentes mostra os dois lados.
