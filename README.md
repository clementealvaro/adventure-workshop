# Adventure Workshop

Motor para aventuras de texto pessoais: um único arquivo HTML, offline, arte e interface no estilo Amiga, parser tolerante em português.

- [`REGRAS.md`](REGRAS.md): as regras do projeto. Único documento normativo.
- [`docs/FORMATO.md`](docs/FORMATO.md): como se escreve uma aventura.

## Estrutura

```
engine/aw.js           motor (validador, parser, execução, saves, busca exaustiva)
engine/ui.js           interface do navegador (só apresentação)
engine/style.css       visual da interface (Workbench do Amiga)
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

Motor 0.2.0. A tela não rola: texto que não cabe para em [MAIS] e espera uma tecla ou um toque, como nos adventures de Amiga.
