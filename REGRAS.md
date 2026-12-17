# Adventure Workshop — Regras

Versão 1.1, 17/12/2026 (arte volta a ser Amiga). Este é o único documento normativo do projeto. Ele consolida o que estava aprovado nos documentos antigos (AW-CORE-001/002/003, AW-DIR-001, AW-ART-001, AW-QA-001), que viram histórico somente leitura. Onde houver conflito, vale este arquivo; onde este arquivo calar, vale o bom senso e não a burocracia antiga.

Mudar uma regra é editar este arquivo num commit que diga por quê.

## 1. O que é

Aventuras de texto pessoais, offline, num único arquivo HTML, com arte no estilo Amiga, parser tolerante em português e ilustrações em pixel art. Cada aventura é feita para ser jogada uma vez, por uma pessoa, e por isso a primeira entrega já precisa ser a definitiva.

Não é plataforma, não é produto, não é fábrica. Menor e excelente vale mais que longo e irregular.

## 2. Papéis

**Álvaro é diretor criativo e jogador.** Define premissa, tom, gosto e limites, e joga. Não testa, não depura, não caça softlock, não valida lista de comandos.

**Claude faz o resto:** design detalhado, implementação, arte, testes, correção e empacotamento.

Nada de spoiler antes da primeira partida. Quando uma decisão criativa for necessária, pergunta-se o mínimo, sem revelar trama.

## 3. Regras do motor

1. **Conteúdo é dado; motor é código.** A aventura é um `adventure.json`. Regra específica de uma aventura nunca entra no motor.
2. **Determinismo.** Mesma aventura, mesmo estado, mesmo comando: mesmo resultado. Nenhuma IA improvisa nada durante a partida.
3. **Ação inválida não muda nada.** Nem estado, nem inventário, nem contador de turnos.
4. **Transição atômica.** Uma ação acontece inteira ou não acontece.
5. **Consumível só some depois de uso bem-sucedido.** Falhou, continua na mão.
6. **Item tem um lugar só.** Nunca duplica, nunca some em silêncio.
7. **Parser tolerante.** Aceita sinônimos, imperativo, primeira pessoa, sem acento, com ou sem artigo, "usar X em Y" e "abrir Y com X". Não inventa objetos. Pergunta quando a ambiguidade é real. Resposta a comando desconhecido ajuda sem entregar a solução.
8. **Progresso não se perde.** O jogo salva sozinho a cada ação. Save corrompido, de outra versão ou de outra aventura é recusado com explicação e nunca contamina a partida atual.
9. **Final é terminal** e tem ilustração exclusiva, que não aparece em nenhum outro lugar do jogo.

## 4. Puzzles e narrativa

- Todo puzzle tem pista justa dentro do mundo. Nada de adivinhação arbitrária, labirinto vazio ou dificuldade inflada pelo parser.
- Puzzles são modelados como dependências verificáveis (o que precisa existir antes de quê).
- Estrutura em cinco funções dramáticas: introdução, exploração, complicação, convergência, revelação. São funções, não capítulos; as porcentagens antigas (15/40/70/90%) são só orientação.
- Escalas de tamanho, ainda não calibradas com dados reais:

| Escala | Cenas | Puzzles | Duração |
|---|---:|---:|---:|
| XS | 3–5 | 2–3 | 10–20 min |
| P | 6–9 | 4–6 | 25–45 min |
| M | 10–16 | 7–11 | 60–100 min |
| G | 17–25 | 12–18 | 2–3 h |
| XL | 26–40 | 19–28 | 4–6 h |

"Cena" é um ambiente visual distinto. P é o padrão sugerido para começar.

## 5. Visual

- **Arte com cara de Amiga** (decisão do Álvaro, 17/12/2026, definitiva). Volta o padrão Amiga e cai o C64 de 03/11/2026. Referências: os adventures da LucasArts e da Sierra na fase Amiga, como Monkey Island, Indiana Jones and the Fate of Atlantis e Loom.
- Base 320×200 (lowres), até 32 cores por imagem tiradas da paleta de 4096 do Amiga (RGB de 4 bits por canal), escala sempre inteira, pixel nítido sem suavização. Degradê com dithering é bem-vindo; cor "de monitor moderno", não.
- A interface de texto também tem cara de Amiga: área de trabalho azul do Workbench 1.3, janela com barra listrada, texto claro sobre preto.
- Arte de cena reflete o estado quando o estado muda algo visível (porta aberta, objeto removido).
- **Rejeição automática:** cenário esquemático de retângulos sem acabamento, objeto importante ilegível, imagem provisória numa aventura real, pixel borrado ou de tamanho irregular, recorte ou esticamento, final reaproveitando imagem de sala.
- A arte é gerada por Claude (gerador de imagem via Figma, arquivo "Adventure Workshop - arte (não abrir)") e o Álvaro não vê nenhuma imagem antes de jogar.
- Toda imagem gerada passa por `tools/amigafy.py` antes de entrar no jogo: recorte 16:10, redução para 320×200, até 32 cores na grade de 4096 do Amiga. Depois, inspeção dentro do jogo. Amostra do resultado: `docs/amostra-amiga.png`.
- Cada imagem tem entrada no manifesto (`art` no JSON) com id, arquivo, tamanho nativo, cena, função e status (`rascunho`, `candidato`, `final`; `teste` só em microaventuras técnicas).
- A arte da microaventura `teste-m0` ainda é C64 e serve só como teste técnico.

## 6. Pronto quer dizer pronto

Uma aventura só é entregue quando passa nos três portões:

- **Funcional:** validador sem erro, busca exaustiva de estados sem final inalcançável, sem softlock e sem violação de invariante; testes da aventura passando (caminho principal, ordens alternativas, sinônimos, falhas, repetição). O build recusa a entrega se qualquer item automático falhar.
- **Visual:** cada imagem conferida dentro do jogo, no tamanho exibido, incluindo variações e final. Nenhuma com status diferente de `final`.
- **Narrativo:** pistas suficientes, nenhuma solução arbitrária, tom coerente, final que paga a viagem.

Sem evidência, o resultado é "não verificado", que não é "passou". Abrir o HTML no navegador não prova nada.

Severidade de defeito: **S0** trava, corrompe, impede vencer ou cria softlock (bloqueia); **S1** puzzle inconsistente, consumível errado, comando essencial recusado (corrigir antes de entregar); **S2** sinônimo plausível faltando, feedback confuso (corrigir de preferência); **S3** polimento.

## 7. Como se avança

- Microaventura descartável valida o motor; a aventura real nunca é cobaia.
- KISS: nenhuma infraestrutura antes de ser necessária. Nada de editor visual antes de existir uma aventura real.
- O repositório é a fonte da verdade. Chat não é.

## 8. Em aberto

Fica de propósito sem decisão até a hora de precisar:

1. Fluxo de criação de uma aventura (briefing, design, arte, revisão). A discutir com o Álvaro.
2. Catálogo de famílias de puzzles.
3. Calibração das escalas com dados reais.
