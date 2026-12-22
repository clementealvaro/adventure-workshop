# Minha Pitashka. Fonte única do texto nas duas línguas: gera
# adventures/minha-pitashka/adventure.json (pt-BR) e adventure.uk.json.
# A estrutura é escrita uma vez só; cada texto é t(português, ucraniano).
#   python3 tools/pitashka/gen.py && node tools/build.js adventures/minha-pitashka
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'adventures', 'minha-pitashka')
INV, NONE = '@inventario', '@nenhum'


class t:
    def __init__(self, pt, uk):
        # Em ucraniano o apóstrofo é letra: sempre o tipográfico.
        self.v = {'pt': self.clean(pt), 'uk': self.clean(uk).replace("'", '’')}

    @staticmethod
    def clean(s):
        return '\n'.join(' '.join(l.split()) for l in s.strip().split('\n'))


def resolve(x, lang):
    if isinstance(x, t): return x.v[lang]
    if isinstance(x, dict): return {k: resolve(v, lang) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return [resolve(v, lang) for v in x]
    return x


# Condições
F = lambda f, v=None: {'flag': f} if v is None else {'flag': f, 'is': v}
AT = lambda l: {'at': l}
NOT = lambda c: {'not': c}
ALL = lambda *c: {'all': list(c)}
ANY = lambda *c: {'any': list(c)}
# Variantes de texto: V((condição, texto), ..., (None, texto))
V = lambda *pairs: [({'when': c, 'text': x} if c else {'text': x}) for c, x in pairs]
SET = lambda **k: {'set': {a.replace('_', '-'): b for a, b in k.items()}}

flags, L, I, R, H = {}, {}, {}, [], []


def fl(*names, v=False):
    for n in names: flags[n] = v


def loc(id, name, art, desc, verbs, **kw):
    L[id] = dict(name=name, nouns=[id], art=art, description=desc, verbs=verbs, exits={}, showExits=False, **kw)


def item(id, at, label, desc, vis=None, **kw):
    d = dict(name=label, label=label, nouns=['x' + id.replace('-', '')], at=at, portable=False, listed=False, description=desc)
    if vis: d['visibleWhen'] = vis
    d.update(kw)
    I[id] = d


def act(id, at, label, vis=None):
    """Botão de ação: um toque já faz."""
    item(id, at, label, label, vis, act='fazer')


def rule(id, verb, obj, text, do=None, when=None, els=None, w=None):
    r = dict(id=id, verb=verb if isinstance(verb, list) else [verb], object=obj, text=text)
    if w: r['with'] = w
    if when: r['when'] = when
    if els is not None: r['else'] = els
    if do: r['do'] = do
    R.append(r)


def say(id, verb, obj, text, when=None, w=None):
    """Só uma fala, sem mudar nada."""
    rule(id, verb, obj, text, None, when, None, w)


def hint(id, when, a, b, c):
    pre = lambda x: t('O velho pigarreia. — ' + x.v['pt'], 'Старий відкашлюється. — ' + x.v['uk'])
    H.append(dict(id=id, when=when, text=[pre(a), pre(b), pre(c)]))


for part in ('texto1.py', 'texto2.py', 'texto3.py'):
    exec(compile(open(os.path.join(HERE, part), encoding='utf-8').read(), part, 'exec'))

CENAS = ['capa', 'arvore', 'arvore-festa', 'ninho', 'ninho-inverno', 'estrada', 'rua', 'restaurante', 'parque', 'parque-tarde',
         'portao', 'hostel', 'cozinha', 'cozinha-dela', 'telhado', 'porteira', 'quintal', 'creditos', 'montanha', 'montanha-ninho', 'final']
ART = {a: dict(file=f'art/{a}.jpg', width=1152, height=768, status='final', scene=a, role='final exclusivo' if a == 'final' else 'cenário') for a in CENAS}

ADV = dict(
    format='aw-adventure/1', meta=dict(META, id='minha-pitashka', version='1.0.0', kind='aventura', scale='M'),
    start={'location': 'capa'}, flags=flags, locations=L, items=I, rules=R, endings=ENDINGS, art=ART, hints=H,
    testing={'explore': {'drop': False}}, ui=UI, messages=MSG,
    lexicon={'verbs': {v: [v] for v in ('maritaca', 'leleka', 'juntos', 'fazer')}})


def words(x, k=None):
    if isinstance(x, str): return len(x.split()) if k in ('description', 'text', 'else') else 0
    if isinstance(x, list): return sum(words(y, k) for y in x)
    if isinstance(x, dict): return sum(words(y, kk) for kk, y in x.items())
    return 0


os.makedirs(OUT, exist_ok=True)
for lang, file in (('pt', 'adventure.json'), ('uk', 'adventure.uk.json')):
    d = resolve(ADV, lang)
    if lang == 'pt': d['langs'] = {'uk': 'adventure.uk.json'}
    json.dump(d, open(os.path.join(OUT, file), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(lang, sum(words(d[k]) for k in ('locations', 'items', 'rules', 'endings', 'hints')), 'palavras')
