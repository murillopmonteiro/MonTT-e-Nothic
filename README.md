# MontRPG: Nothic + MonTT

Uma mesa de RPG online para um grupo pequeno, que roda no seu próprio PC. Não precisa de conta, assinatura nem instalação de pacotes: só Python e um navegador.

- **Nothic** (`nothic.html` + `nothic.py`): a mesa. Mapa com tokens, névoa, luz dinâmica e portas, chat com dados rolados no servidor, iniciativa, fichas de D&D 5e, statblocks, aliados, documentos e PDFs, efeitos de magia e várias campanhas.
- **MonTT Maker** (`MonTT.html`): o editor de mapas. Pisos, paredes, portas, props, tokens, névoa e gerador de masmorras. **Enviar ao Nothic** manda o mapa pronto para a mesa.
- **Light Screen** (`Light Screen.html`): escudo do mestre com tabelas que rolam sozinhas (tesouro, masmorra, encontros).
- **Starter Pack** (pasta `starter/`): 34 statblocks do SRD e 27 magias prontos para começar. As artes dos tokens não estão no GitHub, por direitos autorais. Fica separado do app; veja [`starter/LEIA-ME.md`](starter/LEIA-ME.md).

## Começar em 1 minuto

1. Instale o [Python 3](https://www.python.org/downloads/) (marque **Add Python to PATH**).
2. Para jogadores de fora da sua casa, instale o túnel da Cloudflare: `winget install Cloudflare.cloudflared`.
3. Dois cliques em **`Nothic.pyw`**. Abre o painel e a mesa já liga.
4. **Túnel → Ligar**, copie o link dos **Jogadores** e mande no grupo, trocando `SeuNome` pelo nome de cada um.
5. Abra o link do **Mestre (mesa)** para você. Esse link é segredo.

O passo a passo completo está em [`TUTORIAL.txt`](TUTORIAL.txt), e as rolagens e macros em [`MACROS.txt`](MACROS.txt).

Sem o painel, no terminal: `py nothic.py` mostra os links, e `cloudflared tunnel --url http://localhost:8765` abre o túnel. Opções do servidor: `--lan` (outros PCs da rede), `--porta 8770` e `--teste` (autoteste).

## Arquivos

| Arquivo | O que é |
|---|---|
| `Nothic.pyw` | Painel com botões: liga e desliga a mesa e o túnel e mostra os links. |
| `nothic.py` | Servidor da mesa. Guarda o estado, rola os dados e decide quem pode o quê. |
| `nothic.html`, `nothic-luz.js` | A mesa no navegador e a luz dinâmica. |
| `MonTT.html` | Editor de mapas. |
| `Light Screen.html`, `lightscreen-core.js`, `encounters-data.js` | Escudo do mestre e tabelas. |
| `token-stamper.html` | Ferramenta que recorta artes em tokens redondos. |
| `starter/` | Starter Pack (separado do app). |
| `vendor/pdfjs/` | [pdf.js](https://github.com/mozilla/pdf.js), para ler PDFs na mesa (Apache-2.0). |
| `PLANO-VTT.md` | O plano e o histórico das funções. |
| `MODS.md` | Como modificar o código e trocar de sistema. |

**Fora do repositório:**
- `campanha*.json` e `uploads/`: os dados de cada mesa. Cada campanha guarda o segredo do link do mestre, então não suba esses arquivos.
- `assets/`: pisos, paredes e portas de um pacote comercial. Sem eles o MonTT usa o estilo desenhado.
- `starter/img/`: as artes dos tokens.

## Feito com Claude Code

Este aplicativo foi feito com o uso do [Claude Code](https://claude.com/claude-code), o assistente de programação da Anthropic. Todo o código foi revisado, testado e aprovado por Murillo P. Monteiro antes de entrar no projeto.

## Open source e feedback

O código é **open source**, sob a [licença MIT](LICENSE): use, modifique e distribua como quiser. Para trocar de sistema ou mexer em alguma parte, comece pelo [`MODS.md`](MODS.md). Achou um bug, tem uma ideia ou fez algo legal com o código? Abra uma *issue* aqui no GitHub, todo feedback é bem-vindo.

## Direitos autorais

O código é livre, mas **as artes não são**. Antes de usar ou compartilhar qualquer imagem, leia [`DIREITOS-AUTORAIS.md`](DIREITOS-AUTORAIS.md). Em resumo:
- as artes dos tokens são dos seus artistas e não podem ter uso público;
- os mapas podem, mas com cuidado;
- as regras de D&D vêm do SRD 5.2, sob licença CC-BY-4.0.

Este é um projeto de fãs, não oficial, e não tem ligação com a Wizards of the Coast.
