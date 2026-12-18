# CONTÉM SPOILERS. Gera adventures/mavka-preludio-uk/adventure.json a partir da
# versão portuguesa: troca textos (uk_texts.py), vocabulário, mensagens e léxico.
#   python3 tools/mavka/gen.py && python3 tools/mavka/uk.py
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from uk_texts import UK

ROOT = os.path.join(HERE, '..', '..')
PT = json.load(open(os.path.join(ROOT, 'adventures', 'mavka-preludio', 'adventure.json'), encoding='utf-8'))

TEXT_KEYS = {'name', 'description', 'text', 'else', 'label', 'title'}
SKIP = {'nouns', 'adjectives', 'aliases', 'id', 'file', 'art', 'status', 'scene', 'role', 'to', 'at', 'verb', 'object', 'with', 'on'}

def extract(d):
    out = []
    def walk(x, key=None):
        if isinstance(x, str):
            if key in TEXT_KEYS and x not in out: out.append(x)
        elif isinstance(x, list):
            for y in x: walk(y, key if key in TEXT_KEYS else None)
        elif isinstance(x, dict):
            for k, v in x.items():
                if k in SKIP: continue
                walk(v, k)
    walk({k: v for k, v in d.items() if k not in ('messages', 'ui', 'lexicon', 'meta')})
    for k, v in d['messages'].items():
        if isinstance(v, str) and v not in out: out.append(v)
    return out

src = extract(PT)
if len(src) != len(UK):
    sys.exit(f'tradução desalinhada: {len(src)} textos em português, {len(UK)} em ucraniano')
T = dict(zip(src, UK))

def tr(x, key=None):
    if isinstance(x, str):
        return T.get(x, x) if key in TEXT_KEYS else x
    if isinstance(x, list):
        return [tr(y, key if key in TEXT_KEYS else None) for y in x]
    if isinstance(x, dict):
        return {k: (v if k in SKIP else tr(v, k)) for k, v in x.items()}
    return x

d = {k: (tr(v) if k not in ('messages', 'ui', 'lexicon', 'meta') else v) for k, v in PT.items()}

d['meta'] = dict(PT['meta'], id='mavka-preludio-uk', version='1.0.0', title='МАВКА · ПРЕЛЮДІЯ', language='uk',
  search='Текстова пригода, ілюстрована як українська книжка казок початку XX століття: акварель і туш на кремовому папері. Торкаєшся дій і слів або пишеш українською, щоб досліджувати ліс наприкінці зими. Схожа на класичні пригодницькі ігри, створена для тих, хто ніколи в них не грав.',
  note='CONTÉM SPOILERS. Versão ucraniana gerada por tools/mavka/uk.py.')

# Vocabulário: formas de caso ucranianas (o parser não declina sozinho).
NOUNS = {
 'salgueiro-arvore': ['верба', 'вербу', 'вербою', 'вербі', 'верби', 'дерево', 'віти', 'гілля', 'кора', 'кору'],
 'ramo': ['гілка', 'гілку', 'гілкою', 'гілці', 'гілки', 'гілочка', 'гілочку', 'прут', 'лозина', 'лозину'],
 'gelo-lago': ['крига', 'кригу', 'кригою', 'кризі', 'лід', 'льоду', 'озеро'],
 'ninho': ['гніздо', 'гнізда', 'гніздом', 'гнізді', 'береза', 'березу', 'березі'],
 'pena-alta': ['перо', 'пера', 'пером', 'пірце'],
 'pena': ['перо', 'пера', 'пером', 'перу', 'пірце'],
 'kuts': ['куць', 'куця', 'куцю', 'куцеві', 'куцем', 'чортик', 'чортика', 'чортикові', 'чортику', 'чортиком', 'біс', 'біса'],
 'faquinha': ['ножик', 'ножика', 'ножиком', 'ніж', 'ножа', 'ножем'],
 'apito': ['сопілочка', 'сопілочку', 'сопілочкою', 'сопілка', 'сопілку', 'сопілкою', 'сопілці', 'сопілочці', 'свисток', 'свистка', 'свистком', 'дудочка', 'дудочку'],
 'vodyanyk': ['водяник', 'водяника', 'водяникові', 'водянику', 'водяником', 'обличчя'],
 'roda': ['колесо', 'колеса', 'млин', 'млина'],
 'rio-agua': ['річка', 'річку', 'річкою', 'річці', 'ріка', 'ріку', 'вода', 'воду', 'водою', 'течія'],
 'vassoura': ['віник', 'віника', 'віником', 'мітла', 'мітлу', 'мітлою'],
 'zlydni': ['злидні', 'злиднів', 'злидням', 'злиднями', 'створіння', 'істоти', 'істот'],
 'forno': ['піч', 'печі', 'піччю', 'грубка', 'грубку'],
 'prateleira': ['полиця', 'полицю', 'полиці', 'полицею'],
 'tabaco': ['кисет', 'кисета', 'кисетом', 'тютюн', 'тютюну', 'тютюном'],
 'passarinho': ['свистунець', 'свистунця', 'свистунцем', 'пташка', 'пташку', 'пташкою', 'іграшка', 'іграшку'],
 'farinha': ['борошно', 'борошна', 'борошном', 'мішечок', 'мішечка', 'мішок', 'мука', 'муку'],
 'pederneira': ['кресало', 'кресала', 'кресалом', 'кремінь', 'кременя', 'кременем'],
 'massa': ['тісто', 'тіста', 'тістом', 'тісту', 'грудка', 'грудку'],
 'cotovia': ['жайворонок', 'жайворонка', 'жайворонком', 'жайворонку', 'жайворонкові', 'булочка', 'булочку'],
 'carvalho-arvore': ['дуб', 'дуба', 'дубом', 'дубу', 'стовбур'],
 'oco': ['дупло', 'дупла', 'дуплом', 'дуплі'],
 'lisovyk': ['лісовик', 'лісовика', 'лісовикові', 'лісовику', 'лісовиком', 'дідусь', 'дідуся', 'старий', 'старого'],
 'potercha': ['потерчата', 'потерчат', 'потерчатам', 'потерчатами', 'потерча', 'діти', 'дітей', 'дітям', 'вогники', 'вогників', 'вогникам'],
 'perelesnyk': ['перелесник', 'перелесника', 'перелесникові', 'перелеснику', 'перелесником', 'хлопець', 'хлопця', 'юнак', 'юнака', 'іскри'],
 'fio': ['нитка', 'нитку', 'ниткою', 'нитці', 'нитки'],
 'fenda': ['щілина', 'щілину', 'щілиною', 'щілині', 'скеля', 'скелю', 'скелі'],
 'sombra': ['тінь', 'тіні', 'тінню', 'постать'],
}
ADJS = {
 'ramo': ['вербова', 'вербову', 'довга'], 'ninho': ['лелече'], 'pena': ['біле', 'лелече'],
 'apito': ['вербова', 'вербову'], 'passarinho': ['глиняний', 'глиняну', 'глиняна', 'мальована'],
 'massa': [], 'cotovia': ['тістяний', 'тістяного'], 'fio': ['червона', 'червону', 'червоною'],
}
missing = set(d['items']) - set(NOUNS)
if missing: sys.exit(f'faltam substantivos ucranianos: {missing}')
for id_, it in d['items'].items():
    it['nouns'] = NOUNS[id_]
    it['adjectives'] = ADJS.get(id_, [])

LOC_NOUNS = {
 'salgueiro': ['верба', 'берег'], 'lago': ['озеро'], 'rio': ['річка', 'ріка', 'млин'],
 'choupana': ['хатина', 'хатину', 'хата', 'хату'], 'carvalho': ['дуб'], 'pantano': ['болото'],
 'trilha': ['стежка', 'стежку', 'розвилка'], 'rocha': ['скеля', 'скелю'],
}
EXIT_ALIASES = {
 'salgueiro': ['верба', 'вербу'], 'lago': ['озеро'], 'rio': ['річка', 'ріку', 'річку', 'млин'],
 'choupana': ['хатина', 'хатину', 'хата', 'хату'], 'carvalho': ['дуб', 'ліс'], 'pantano': ['болото'],
 'trilha': ['стежка', 'стежку'], 'rocha': ['скеля', 'скелю', 'вгору'],
}
for lid, loc in d['locations'].items():
    loc['nouns'] = LOC_NOUNS[lid]
    for dir_, ex in loc.get('exits', {}).items():
        if isinstance(ex, dict) and 'aliases' in ex:
            ex['aliases'] = EXIT_ALIASES[ex['to']] if not (lid == 'trilha' and dir_ == 'oeste') else ['навпростець', 'іскри', 'манівці']

d['ui'] = dict(PT['ui'], echo='label', moreLabel='▸ торкнися, щоб читати далі', aloneLabel='✓ лише це',
  labels={'olhar': 'Оглянути', 'pegar': 'Взяти', 'usar': 'Використати', 'falar': 'Говорити', 'dar': 'Дати', 'dica': 'Підказка'})

msgs = {k: T.get(v, v) if isinstance(v, str) else v for k, v in PT['messages'].items()}
msgs.update({
 'empty': 'Скажи щось. ДОПОМОГА покаже приклади.',
 'unknownNoun': 'Тут нічого такого не видно.',
 'needObject': 'Що саме?',
 'needWith': 'З чим?',
 'ambiguous': 'Що саме: {list}?',
 'taken': 'Взято: {item}.',
 'takenAllNone': 'Тут нема чого взяти.',
 'alreadyHave': 'Це вже в тебе.',
 'cantTake': 'Це не зрушити з місця.',
 'dropped': 'Покладено: {item}.',
 'notCarrying': 'У тебе цього немає.',
 'noExit': 'Туди не пройти.',
 'exitBlocked': 'Дорога закрита.',
 'where': 'Куди?',
 'inventoryEmpty': 'У тебе нічого немає.',
 'inventory': 'У тебе: {list}.',
 'noSpecial': 'Нічого особливого.',
 'nothingHappens': 'Нічого не відбувається.',
 'cantUse': 'Не видно, як це тут використати.',
 'wait': 'Минає час.',
 'ended': 'Ця історія скінчилася. Напиши СПОЧАТКУ, щоб почати знову.',
 'and': 'і', 'or': 'чи',
 'dirNames': {'norte': 'північ', 'sul': 'південь', 'leste': 'схід', 'oeste': 'захід',
              'cima': 'вгору', 'baixo': 'вниз', 'dentro': 'всередину', 'fora': 'назовні'},
 'uiResumed': '(Продовжуємо з того місця, де ти зупинилася.)',
 'uiYes': ['так', 'т', 'yes', 'y', 'sim', 's'],
 'uiNo': 'Гаразд, граємо далі.',
 'uiRestartAsk': 'Це зітре все, що ти пройшла. Точно? (ТАК / НІ)',
 'uiLoadFail': '(Не вдалося відновити збережену гру. Починаємо спочатку.)',
})
d['messages'] = msgs

d['lexicon'] = {
 'verbs': {
  'olhar': ['оглянути', 'оглянутися', 'озирнутися', 'дивитися', 'подивитися', 'глянути', 'роззирнутися'],
  'examinar': ['розглянути', 'роздивитися', 'вивчити', 'читати', 'обшукати', 'оглянь'],
  'pegar': ['взяти', 'візьми', 'беру', 'підняти', 'підібрати', 'забрати', 'брати'],
  'largar': ['кинути', 'залишити', 'викинути'],
  'inventario': ['інвентар', 'речі', 'торба', 'сумка'],
  'ir': ['йти', 'іти', 'піти', 'іди', 'йди', 'рушити', 'ходити'],
  'usar': ['використати', 'використай', 'використовувати', 'застосувати', 'вжити'],
  'falar': ['говорити', 'поговорити', 'розмовляти', 'спитати', 'запитати', 'сказати', 'заговорити'],
  'dar': ['дати', 'дай', 'віддати', 'подарувати', 'показати', 'запропонувати'],
  'colocar': ['покласти', 'поклади', 'вкласти', 'поставити', 'засунути', 'посадити'],
  'quebrar': ['зламати', 'розбити', 'вдарити', 'стукнути', 'бити'],
  'empurrar': ['штовхнути', 'натиснути'],
  'puxar': ['потягнути', 'смикнути'],
  'mover': ['посунути', 'зрушити'],
  'tocar': ['торкнутися', 'доторкнутися', 'помацати'],
  'comer': ['їсти', 'зїсти', 'куштувати', 'скуштувати'],
  'esperar': ['чекати', 'зачекати'],
  'ajuda': ['допомога', 'довідка', 'допоможи'],
  'dica': ['підказка', 'підкажи', 'порада'],
  'reiniciar': ['спочатку', 'заново', 'перезапуск'],
  'cortar': ['різати', 'вирізати', 'стругати', 'зрізати'],
  'varrer': ['мести', 'підмести', 'вимести', 'прибрати'],
  'amarrar': ["зав'язати", "прив'язати", "пов'язати", 'одягнути', 'вдягнути'],
  'soprar': ['дмухнути', 'подути', 'свиснути', 'засвистіти', 'заграти', 'грати', 'зіграти'],
  'assar': ['спекти', 'пекти', 'випекти'],
  'acender': ['запалити', 'розпалити', 'підпалити'],
  'misturar': ['замісити', 'місити', 'змішати', 'намочити'],
  'chamar': ['кликати', 'покликати', 'співати', 'заспівати'],
  'acordar': ['розбудити', 'будити'],
 },
 'dirs': {'norte': ['північ', 'пн'], 'sul': ['південь', 'пд'], 'leste': ['схід', 'сх'], 'oeste': ['захід', 'зх'],
          'cima': ['вгору', 'нагору', 'піднятися'], 'baixo': ['вниз', 'донизу', 'спуститися'],
          'dentro': ['всередину', 'увійти', 'зайти'], 'fora': ['вийти', 'назовні', 'надвір']},
 'preps': ['з', 'із', 'зі', 'до', 'на', 'в', 'у', 'для', 'біля', 'під', 'над', 'разом'],
 'stop': ['цей', 'цю', 'ця', 'це', 'той', 'ту', 'та', 'мій', 'мою', 'моє', 'свій', 'свою', 'будь', 'ласка', 'ще', 'ну', 'й', 'і', 'а'],
 'all': ['все', 'усе', 'всі', 'усі'],
 'freeform': PT['lexicon'].get('freeform', []),
 'ignore': ['зап\'ясток', 'зап\'ястку', 'руку', 'руці'],
}

for a in d['art'].values():
    a['file'] = '../mavka-preludio/' + a['file']

out = os.path.join(ROOT, 'adventures', 'mavka-preludio-uk')
os.makedirs(out, exist_ok=True)
json.dump(d, open(os.path.join(out, 'adventure.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(src), 'textos')
