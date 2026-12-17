# Adventure Workshop

Motor para aventuras de texto pessoais: um único arquivo HTML, offline, arte no estilo Amiga, interface retrô, parser tolerante em português.

- [`REGRAS.md`](REGRAS.md): as regras do projeto. Único documento normativo.
- [`docs/FORMATO.md`](docs/FORMATO.md): como se escreve uma aventura.

## Estrutura

```
engine/aw.js           motor (validador, parser, execução, saves, busca exaustiva)
engine/ui.js           interface do navegador (só apresentação)
engine/style.css       visual da interface (cara C64 por enquanto)
engine/template.html   esqueleto do HTML final
tools/build.js         empacota uma aventura num HTML único
tools/make-test-art.py gera a arte de teste da microaventura
adventures/teste-m0/   microaventura técnica descartável
tests/                 testes automáticos (node:test, sem dependências)
```

## Uso

Requer Node 20 ou mais novo. Sem `npm install`: não há dependências.

```
npm test
node tools/build.js adventures/teste-m0     # gera dist/teste-m0-0.1.0.html
```

O build é bloqueado se o validador achar erro, se faltar arte ou se a busca exaustiva de estados encontrar final inalcançável, softlock ou violação de invariante.

## Estado

Motor 0.1.0. Testado com a microaventura `teste-m0` (XS, 2 locais, 3 puzzles). Nenhuma aventura real ainda.
