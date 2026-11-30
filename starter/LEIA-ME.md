# Starter Pack do Nothic

O conteúdo vem do documento "Nothic StarterPack": 38 statblocks, tokens, 30 magias, 20 mapas e condições especiais.

O Starter Pack é separado do app: o Nothic e o MonTT funcionam sem esta pasta, e ela pode ser trocada por outro pacote (de outro sistema, inclusive).

> **Artes:** os tokens em `starter/img/` pertencem aos seus artistas e são só para uso pessoal. Nada de uso público. Leia [`../DIREITOS-AUTORAIS.md`](../DIREITOS-AUTORAIS.md) antes de compartilhar qualquer imagem.

## Como fica organizado

O pacote é um **catálogo** que fica na pasta `starter/`. Uma campanha não carrega o catálogo inteiro. O mestre abre o catálogo e traz só o que vai usar, e só isso entra no `campanha-*.json`. Assim cada campanha continua leve.

| O quê | Tamanho | Onde fica |
|---|---|---|
| Statblocks, magias, condições (texto) | dezenas de KB | `starter/*.json`, no git |
| Tokens e mapas (imagens) | centenas de MB | `starter/img/`, **fora do git**, baixado uma vez num `.zip` |

- **No Nothic:** a aba Fichas tem o botão **+ Starter Pack** (só aparece para o mestre). Ele abre o catálogo com busca, e cada clique copia um statblock para a campanha. O que já está na campanha aparece marcado com ✓.
- **Imagens:** as artes dos tokens são de outros artistas, então **não estão no GitHub**. Quem joga com a gente recebe o `.zip` direto do autor do projeto e descompacta dentro da pasta `starter/`, o que cria `starter/img/`. O catálogo aponta direto para `/starter/img/...`, então nada é copiado para `uploads/`. Sem o `.zip`, o **+ Starter Pack** traz só os statblocks.

## Statblocks: 34 no GitHub (38 com os do livro)

`starter/statblocks.json` foi gerado por `starter/fonte/conv.py` a partir do SRD 5.2 oficial. A fonte é o JSON do 5e-bits, e os textos foram traduzidos à mão em `starter/fonte/pt.json`.

- As regras são as de 2024.
- Os ataques e danos usam as macros do Nothic: clicar na ação rola o acerto e o dano.
- O conversor conferiu cada acerto e cada dano médio contra o livro e todos batem.
- As salvaguardas, perícias, usos por dia e recargas já vêm marcados.

Algumas versões precisaram de escolha:

| Item do documento | Versão usada |
|---|---|
| Kobold, Goblin, Gnoll, Bugbear | Guerreiro (Kobold Warrior, Goblin Warrior…) |
| Acólito | Priest Acolyte |
| Dragão Vermelho | Adulto, ND 17 |
| Vampiro | forma de vampiro, ND 13 |
| Orc | SRD 2014, porque o 2024 não tem orc |

> **Os 4 que não estão no SRD não vêm no GitHub:** Banshee, Nótico, Devorador de Mentes (Mind Flayer) e Observador (Beholder). As fichas deles são do Livro dos Monstros (2014), da Wizards of the Coast, e publicar esse texto violaria os direitos autorais. Os **tokens** deles continuam no pacote de imagens; só as fichas ficam de fora.
>
> Quem tem o livro pode criar essas fichas com **+ Statblock** na mesa, ou montar um `starter/livro.json` no mesmo formato do `statblocks.json`. Se esse arquivo existir, o **+ Starter Pack** junta as fichas dele ao catálogo. Ele fica fora do git (está no `.gitignore`).

## Tokens: 102 artes

`py -I starter/fonte/tokens.py "<pasta com os PNGs carimbados>"` lê a pasta e as subpastas. Ele copia as artes para `starter/img/tokens/` e gera `starter/img/tokens.json` (statblock → artes, mais os grupos avulsos). Os dois ficam fora do git e vão no `.zip`.

- **Monstros:** 41 artes para 26 statblocks.
- **Grupos avulsos** (só tokens, sem statblock): Anões 10, Elfos 12 (com 2 drows), Halflings 10, Tieflings 10, Draconatos 5, Humanos 3 e Classes 13. No **+ Starter Pack**, um clique no grupo cria os modelos numa pasta com o nome dele. As classes entram como Player e as espécies como NPC.
- A tabela `GRUPOS`/`CLASSES` do script diz qual prefixo de arquivo vai para qual grupo.

- Ao trazer um statblock pelo **+ Starter Pack**, cada arte dele vira um modelo na aba Tokens, na pasta "Starter Pack". O modelo já vem ligado à ficha, com o tamanho do statblock (Grande = 2×2…) e como inimigo ou NPC.
- Sem o `.zip`, o botão traz só o statblock.
- O nome do arquivo decide o statblock (`Esqueleto 2.png` → Esqueleto). Nomes diferentes ficam na tabela `NOMES` do script (Strahd e Cria Vampírica → Vampiro).
- Ainda sem arte: Goblin e 11 statblocks de NPC (Acólito, Assassino, Bandido, Capitão Bandido, Berserker, Cavaleiro, Cultista, Guarda, Nobre, Plebeu, Sacerdote).

## Magias: 27 magias e 2 Canalizar Divindade

`starter/magias.json` traz os textos oficiais do SRD 5.2 (2024), traduzidos. Nuvem de Adagas não está no SRD e foi escrita à mão. As duas Canalizar Divindade são características do clérigo, então ficam em `talentos`.

- **Na ficha:** o nome da magia (e da característica) sugere as do Starter Pack. Escolher uma preenche o resto: círculo, escola, tempo, alcance, componentes, duração, acerto ou CD, dano e descrição.
- **Efeito no mapa:** ao clicar em **Lançar**, cada uma tem a sua animação (`FXR` e `NOME_FX` no `nothic.html`). O efeito acha o alvo como o ataque já fazia: o inimigo mais perto ao alcance.
  - **Raios, mísseis e toques:** saem do token de quem lança e vão até o alvo.
  - **Escudo, Onda Trovejante, Parar o Tempo e as Canalizar Divindade:** aparecem no próprio token.
  - **Bola de Fogo, Nuvem de Adagas, Esfera Flamejante, Zona da Verdade, Curar em Massa, Círculo da Morte e Revivificar:** abrem a mira para clicar no mapa.
  - Sem token na mesa, qualquer uma abre a mira.
- O nome também vale em inglês (Fireball, Magic Missile…), e o `/fx misseis` do chat também funciona.

- **Efeitos contínuos:** Nuvem de Adagas, Zona da Verdade e Parar o Tempo ficam no mapa até alguém apagar, como uma área: botão direito → Apagar. Parar o Tempo deixa a mesa inteira em preto e branco, menos quem lançou, e some com botão direito em qualquer lugar do mapa.
- **No painel ✨ Magia:** a lista "Outras magias…" traz todas, por círculo.

## Condições especiais

No menu de condições do token (e na ficha), o grupo **Outros** traz Inspiração de Bardo, Armadura Arcana, Aumento de Atributo, Fúria, Perdição, Ilusão, Marca do Caçador e Haste. Cada uma tem ícone e, no menu, um lembrete da regra ao passar o mouse. Duas também mudam o token: **Ilusão** deixa o token todo azul, piscando de leve, e **Fúria** acende atrás dele um brilho de fogo arredondado nos lados, com pontas só no topo, que ondula e sobe.

Fora do grupo Outros, entrou também **Morrendo** na lista normal: o token fica em preto e branco com uma caveira flutuando em cima.

## Próximos passos

1. Tokens que faltam: Goblin e os NPCs acima. A arte passa pelo `token-stamper` e entra no `.zip`.
2. Mapas (20): mesmo esquema do `.zip`, e o catálogo cria a página com a grade.
