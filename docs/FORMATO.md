# Formato da aventura (`aw-adventure/1`)

Uma aventura é uma pasta em `adventures/<id>/` com um `adventure.json` e uma pasta `art/` com PNGs. O validador (`AW.validate`) é a referência executável deste formato; o exemplo completo é `adventures/teste-m0/adventure.json`.

## Topo

| Campo | Obrigatório | O que é |
|---|---|---|
| `format` | sim | sempre `"aw-adventure/1"` |
| `meta` | sim | `id` (a-z, 0-9, hífen), `title`, `version`, `kind` (`teste` ou `aventura`), `scale` (XS/P/M/G/XL), `language` |
| `intro` | não | `{ text, art? }` mostrado no começo |
| `start` | sim | `{ location }` |
| `flags` | não | `{ nome: valorInicial }`; toda flag usada precisa estar aqui |
| `locations` | sim | locais, por id |
| `items` | não | objetos (portáteis ou cenário), por id |
| `rules` | sim | lista ordenada de regras; a primeira que casar vence |
| `endings` | sim | finais, por id |
| `art` | sim | manifesto de imagens, por id |
| `lexicon` | não | `verbs: { canonico: [formas...] }` para verbos novos ou sinônimos; `freeform: [verbos]` para verbos de texto livre (códigos, senhas); `ignore: [palavras]` que o parser descarta ("rosto" em "amarrar meia no rosto") |
| `lexicon` (outras línguas) | não | `dirs: { norte: ['північ'] }`, `preps`, `stop` e `all` acrescentam direções, preposições, palavras descartadas e palavras de "tudo". O parser aceita cirílico; sem preposição, "дати перо куцю" é cortado em dois objetos |
| `testing` | não | `{ explore: { drop: false } }` faz a busca exaustiva ignorar LARGAR (para aventuras com muitos itens); o build então exige que nenhum item cobrado por saída possa ser largado |
| `ui` | não | `theme` (`"livro"`: papel creme, ilustração sem pixel, layout em duas colunas em tela deitada), `moreLabel` (texto do [MAIS]), `labels` (rótulos dos verbos), `clearEachTurn` (o texto anterior some a cada ação), `fullPage` (durante o [MAIS] os botões saem e o texto usa a tela toda), `echo: "label"` (eco do clique em rótulos, para línguas que declinam), `aloneLabel`, `joins` e `{ "buttons": true }` liga a camada de botões (Olhar, Pegar, Usar, Falar); ou uma lista de verbos de `PAD_VERBS` em `engine/aw.js`. Com ela, o build exige que todos os finais sejam alcançáveis só clicando, sem estado preso |
| `hints` | não | lista de `{ id, when, text: [vaga, clara, resposta] }`. O verbo DICA mostra a primeira cuja condição vale; pedir de novo sobe um nível. O nível vive na sessão: dica não muda estado nem save |
| `messages` | não | sobrescreve mensagens padrão; `messages.fallback.<verbo>` muda a resposta neutra de um verbo |

## Locais

```json
"deposito": {
  "name": "Depósito",
  "nouns": ["deposito"],
  "description": "texto" ,
  "art": "deposito",
  "exits": {
    "norte": { "to": "patio", "when": { "flag": "porta-aberta" }, "else": "Emperrada.", "aliases": ["porta"], "hidden": false }
  }
}
```

`description` e `art` aceitam variantes: lista de `{ "when": condição, "text"|"art": ... }`, a primeira que valer é usada (deixe a última sem `when`). Direções: norte, sul, leste, oeste, cima, baixo, dentro, fora. `aliases` e `nouns` do destino permitem "ir para a porta", "entrar na cozinha". Saída com `hidden: true` só aparece quando `when` vale. `text` é dito ao passar; `label` muda o nome do botão da saída. O `else` de uma saída também aceita variantes `{ when, text }`, para explicar o bloqueio certo. Na lista de saídas, várias direções para o mesmo destino aparecem como uma só.

## Itens

```json
"chave-pequena": {
  "name": "uma chave pequena",
  "nouns": ["chave"],
  "adjectives": ["pequena", "brilhante"],
  "at": "@nenhum",
  "portable": true,
  "listed": true,
  "description": "texto ou variantes",
  "visibleWhen": { "flag": "luz-acesa" },
  "cantTake": "Está pregado no chão.",
  "consumable": false
}
```

`at` é um local, `@inventario` ou `@nenhum` (ainda não existe; uma regra traz depois). Item com `portable: false` é cenário e, por padrão, não aparece na lista "Você vê aqui". `label` muda o texto do botão do item (padrão: `name` sem artigo). `clickable: false` tira o item da camada de botões (cenário puro). `consumable: false` faz o motor recusar qualquer regra que tente consumi-lo.

## Condições

Um objeto com uma ou mais chaves (todas precisam valer) ou uma lista (todas precisam valer):

`{ "flag": "x" }` verdadeira · `{ "flag": "x", "is": 3 }` igual a · `{ "has": "item" }` no inventário · `{ "here": "item" }` visível aqui · `{ "at": "local" }` · `{ "item": "id", "in": "local" }` · `{ "visited": "local" }` · `{ "not": cond }` · `{ "all": [..] }` · `{ "any": [..] }`

## Regras

```json
{
  "id": "forcar-porta",
  "verb": ["usar", "abrir"],
  "object": "pe-de-cabra",
  "with": "porta",
  "at": "deposito",
  "when": [ { "has": "pe-de-cabra" } ],
  "else": "Você precisa estar segurando o pé de cabra.",
  "text": "A porta cede.",
  "do": [ { "set": { "porta-aberta": true } }, { "consume": "pe-de-cabra" } ],
  "once": false,
  "symmetric": true
}
```

`object` pode ser uma lista de itens. `text` e `else` aceitam variantes `{ when, text }`, como as descrições. Com verbo de texto livre, use `"literal": "9402"` no lugar de `object` (espaços são ignorados: "9 4 0 2" vale).

Casa quando verbo, objeto e `with` batem (com `symmetric`, que é o padrão, "usar porta com pé de cabra" também casa). Se `when` falha: com `else`, responde e para sem mudar nada; sem `else`, tenta a próxima regra. Regras vêm antes dos verbos embutidos, então uma regra `pegar estatua` pode bloquear o pegar padrão.

Gatilho de entrada: `{ "id": "...", "on": "enter", "at": "local", "once": true, "text": "...", "do": [...] }`.

Efeitos (um por objeto): `{ "set": { flag: valor } }` · `{ "move": { item: destino } }` (local, `@aqui`, `@inventario`, `@nenhum`) · `{ "consume": item }` · `{ "take": item }` · `{ "goto": local }` · `{ "say": "texto" }` · `{ "art": id }` (imagem só nesta resposta) · `{ "end": final }`.

## Verbos embutidos

olhar, examinar, pegar (inclui "pegar tudo"), largar, ir, inventário, esperar, ajuda, reiniciar. Os demais verbos padrão (usar, abrir, fechar, empurrar, puxar, mover, falar, dar, colocar, ligar, desligar, quebrar, comer, beber, cheirar, ouvir, tocar) só fazem algo quando uma regra os usa; senão dão resposta neutra. Lista completa de sinônimos em `DEFAULT_VERBS` no `engine/aw.js`. Imperativo e primeira pessoa (pega, pegue, pego) são gerados automaticamente.

## Finais e arte

```json
"endings": { "liberdade": { "title": "LIBERDADE", "text": "...", "art": "final-liberdade" } },
"art": { "final-liberdade": { "file": "art/final-liberdade.png", "width": 320, "height": 200, "status": "final", "scene": "final", "role": "final exclusivo" } }
```

Todo final exige arte própria, que não pode ser usada por nenhum local nem por outro final. O build confere se a imagem (PNG ou JPEG) existe e tem o tamanho declarado. JPEG é para ilustração (tema livro); arte de pixel continua PNG.

## Camada de botões

Para quem nunca jogou adventure. Uma barra de verbos e uma linha de objetos (itens visíveis aqui, itens na mão marcados com •, saídas com →) ficam entre o texto e o campo de comando. Clicar só monta um comando de texto e o manda ao parser, ecoado no log como se tivesse sido digitado; o campo continua aceitando texto. Sem verbo escolhido, clicar num objeto examina. Verbo de dois objetos (Usar, Dar) espera o segundo; clicar de novo no verbo executa só com o primeiro. A frase de cada objeto é a menor que o parser resolve sem ambiguidade naquele estado (`AW.nounPhrase`).

Verbo de dois objetos (Usar, Dar): se a ação com um objeto só já funciona naquele estado, ela roda direto; senão aparece o botão "só isso" e o jogo espera o segundo objeto. Cliques viram intenções resolvidas (`AW.stepIntent`), não texto.

## Outra língua

Mensagens do motor ficam em `messages` (inclui `and`, `or`, `dirNames` e `ui*` da interface). Verbos novos ou traduzidos vão em `lexicon.verbs` apontando para o verbo canônico em português.

## Duas línguas no mesmo jogo (0.4)

`"langs": { "uk": "adventure.uk.json" }` no `adventure.json` embute outra versão da mesma aventura. O build exige que as duas tenham exatamente o mesmo mundo (`AW.compareLanguages`): ids, condições, regras e efeitos iguais, só o texto muda. O estado e o save são únicos; trocar de língua refaz a última ação na outra, a partir do estado anterior, só para mostrar o texto. `meta.langName` aparece na escolha inicial e `meta.langLabel` no alto da tela.

## Jogo só de toques (0.4)

- `ui.input: false` esconde o campo de texto. Os itens não precisam ter frase que o parser entenda, e cada linha do texto vira um parágrafo. No fim aparece um botão de recomeçar (`messages.uiRestart`).
- `ui.padVerbs: { id: { label, cmd, two?, bare?, only?, verb?, sep? } }` cria botões de verbo próprios (o verbo também precisa estar em `lexicon.verbs`).
- `locations.x.verbs`: os botões daquele lugar, como lista ou como variantes `[{ when, verbs }]`. `[]` deixa só os botões de ação.
- Item com `act: "<verbo>"` vira botão de ação: um toque já executa o verbo nele.
- Item com `tap: "<botão>"`: tocar nele sem verbo escolhido começa aquele verbo em vez de olhar.
- `locations.x.curtain: ms`: a tela escurece, os botões somem e só voltam depois desse tempo. Se o jogo for fechado ali, ele reabre já executando a primeira ação do lugar.
