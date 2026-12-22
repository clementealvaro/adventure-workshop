# Minha Pitashka: interface, capa e capítulos I e II (executado por gen.py).
META = dict(title=t('Minha Pitashka', 'Моя Піташка'), language=t('pt-BR', 'uk'),
  langLabel=t('PT', 'УКР'), langName=t('Português', 'Українська'),
  search=t('Aventura ilustrada em português e ucraniano: uma maritaca brasileira e uma cegonha ucraniana se encontram na Irlanda. Joga-se só com toques.',
           'Ілюстрована пригода українською та португальською: бразильський папуга й українська лелека зустрічаються в Ірландії. Грати можна самими дотиками.'),
  note='Presente. Contém o jogo inteiro.')

UI = dict(theme='livro', buttons=['olhar', 'maritaca', 'leleka', 'juntos', 'usar', 'dica'], input=False, echo='label', clearEachTurn=True,
  moreLabel=t('▸ toque para continuar', '▸ торкнися, щоб читати далі'), aloneLabel=t('✓ só essa', '✓ лише це'),
  labels=dict(olhar=t('Olhar', 'Оглянути'), usar=t('Juntar', "З'єднати"), dica=t('Dica', 'Підказка')),
  padVerbs=dict(
    maritaca=dict(label=t('Maritaca', 'Папуга'), cmd='maritaca', sep=' → '),
    leleka=dict(label=t('Leleka', 'Лелека'), cmd='leleka', sep=' → '),
    juntos=dict(label=t('Os dois', 'Разом'), cmd='juntos', sep=' → ')))

MSG = dict(
  cantUse=t('As duas coisas se olham, sem assunto.', 'Ці двоє не мають про що говорити.'),
  nothingHappens=t('Nada acontece.', 'Нічого не відбувається.'),
  noSpecial=t('Nada de especial.', 'Нічого особливого.'),
  noHint=t('O velho pigarreia, mas não diz nada. Agora é só seguir.', 'Старий відкашлюється, але мовчить. Тепер просто йди далі.'),
  ended=t('Esta história chegou até aqui.', 'Ця історія дійшла досюди.'),
  uiResumed=t('(A história continua de onde você parou.)', '(Історія триває з того самого місця.)'),
  uiLoadFail=t('(Não deu para retomar a história. Ela recomeça do início.)', '(Не вдалося продовжити історію. Вона починається спочатку.)'),
  uiRestart=t('Ouvir a história outra vez', 'Послухати історію ще раз'),
  fallback=dict(
    maritaca=t('A maritaca olha, cutuca, opina em voz alta. Não adianta.', 'Папуга роздивляється, штурхає, голосно коментує. Не допомагає.'),
    leleka=t('A leleka inclina o pescoço, avalia e deixa como está.', 'Лелека схиляє шию, оцінює і лишає все як є.'),
    juntos=t('Os dois se entreolham. Para isso não precisa de dois.', 'Обоє перезираються. Для цього двох не треба.')))

ALLV = ['olhar', 'maritaca', 'leleka', 'juntos', 'dica']

# ======================================================================= capa
loc('capa', t('Minha Pitashka', 'Моя Піташка'), 'capa', t("""
Um pássaro velho conta esta história. Diz que duas aves partiram de seus ninhos e voaram para longe, cada qual com seus motivos e pagando seus preços, até um território novo e desconhecido para as duas.
Quem ouve pergunta logo se elas se encontraram. O velho finge que não escutou. História boa, diz ele, começa pelo ninho.
(Para jogar, toque num verbo, lá embaixo, e depois numa palavra sublinhada. Sem verbo, tocar numa palavra é olhar para ela. Se empacar, o botão DICA pede ajuda ao velho. No alto da tela dá para trocar de língua a qualquer momento.)""", """
Цю історію розповідає старий птах. Каже, що двоє птахів покинули свої гнізда й полетіли далеко, кожен зі своєї причини, і кожен заплатив свою ціну, аж до нового краю, незнайомого для обох.
Слухачі одразу питають, чи вони зустрілися. Старий удає, що не чує. Добра історія, каже він, починається з гнізда.
(Щоб грати, торкнися дії внизу, а потім підкресленого слова. Якщо торкнутися слова без дії, ти просто його роздивишся. Не знаєш, що далі? Кнопка ПІДКАЗКА попросить допомоги у старого. Угорі екрана можна будь-коли змінити мову.)"""), [])
act('comecar', 'capa', t('Começar', 'Почати'))
rule('r-comecar', 'fazer', 'comecar', '', [{'goto': 'arvore'}])

# ========================================================= I. ninho da maritaca
fl('coquinho-aberto', 'fenda-tentada', 'partiu')
fl('voos', v=0)
fl('festa', 'argolas-fora')  # capítulo V, mesma árvore
C1 = NOT(F('festa'))
loc('arvore', t('A árvore', 'Дерево'), [{'when': F('argolas-fora'), 'art': 'arvore-festa'}, {'art': 'arvore'}], V(
 (ALL(F('festa'), F('argolas-fora')), t('A árvore de sempre. A fenda agora está vazia, e parece que respira melhor. Lá embaixo, o quintal espera pelos dois.',
  "Те саме дерево. Щілина тепер порожня і наче дихає вільніше. Унизу подвір'я чекає на обох.")),
 (F('festa'), t('É a mesma árvore. A maritaca a mostra para a leleka como quem apresenta a mãe. O galho está no lugar, o sol também, e no fundo da fenda, depois de tantos anos, aquela coisa continua brilhando.',
  'Це те саме дерево. Папуга показує його лелеці так, як знайомлять із мамою. Гілка на місці, сонце теж, а на дні щілини, стільки років по тому, досі щось блищить.')),
 (F('partiu'), t('A árvore já ficou para trás. É a primeira vez que você a vê desse lado.', 'Дерево вже позаду. З цього боку ти бачиш його вперше.')),
 (F('voos', 3), t('Sol, montanha, bando. A árvore de sempre, com o mesmo galho de sempre, já com a marca dos seus pés. Só o horizonte parece ter ficado um pouco mais alto que ela.',
  'Сонце, гори, зграя. Те саме дерево й та сама гілка, на ній уже сліди твоїх лап. Тільки обрій наче став трохи вищим за нього.')),
 (None, t("""Você é uma maritaca. Antes que alguém reclame: sim, esse barulho é você.
No dicionário, maritaca é palavra feminina. Este aqui é macho e nunca abriu o dicionário.
É de manhã, faz sol, e o bando inteiro fala ao mesmo tempo sobre assuntos diferentes. O café da manhã, um coquinho, está fechado. Na fenda do tronco, bem lá no fundo, alguma coisa brilha. Em volta há céu para todos os lados.""",
  """Ти папуга. Бразильський, зелений, марітака. Перш ніж хтось поскаржиться: так, увесь цей галас від тебе.
Ранок, сонце, і вся зграя говорить водночас, кожен про своє. Сніданок, маленький кокос, ще закритий. У щілині стовбура, на самому дні, щось блищить. А навколо небо, куди не глянь.""")),
), [{'when': F('festa'), 'verbs': ALLV}, {'verbs': ['olhar', 'maritaca', 'dica']}])
item('coquinho', 'arvore', t('coquinho', 'кокосик'), V(
 (F('coquinho-aberto'), t('Metade de uma casca, muito bem limpa.', 'Половинка шкаралупи, дуже чисто вилизана.')),
 (None, t('Pequeno, redondo e convencido. A casca é dura, mas o seu bico foi feito para discussões assim.', 'Маленький, круглий і зухвалий. Шкаралупа тверда, але твій дзьоб створений саме для таких суперечок.'))), C1)
item('fenda', 'arvore', t('fenda', 'щілина'), V(
 (F('argolas-fora'), t('Uma fenda comum. Já cumpriu o que tinha de cumprir.', 'Звичайна щілина. Свою справу вона вже зробила.')),
 (F('festa'), t('Estreita e funda, como sempre foi. Lá no fim, o brilho não se cansou de esperar.', 'Вузька й глибока, як і завжди. На дні блищить. Не втомилося чекати.')),
 (None, t('Estreita e funda. Lá no fim, uma coisa redonda brilha quando o sol bate. Está ali desde que você se lembra.', "Вузька й глибока. На дні щось кругле блищить, коли туди заглядає сонце. Воно там, відколи ти себе пам'ятаєш."))))
item('bando', 'arvore', t('bando', 'зграя'), t('Família, vizinhos e gente que ninguém sabe de onde saiu. Todos têm opinião.', 'Родина, сусіди і ще хтось, про кого ніхто не знає, звідки він. І кожен має свою думку.'), C1)
VOO = ALL(C1, NOT(F('partiu')), NOT(F('voos', 3)))
act('voar-norte', 'arvore', t('Voar para o norte', 'Летіти на північ'), VOO)
act('voar-sul', 'arvore', t('Voar para o sul', 'Летіти на південь'), VOO)
act('voar-longe', 'arvore', t('Voar para bem longe', 'Летіти далеко-далеко'), VOO)
act('partir', 'arvore', t('Partir', 'Вирушити'), ALL(C1, F('voos', 3), F('coquinho-aberto'), NOT(F('partiu'))))
act('pagina-1', 'arvore', t('Virar a página', 'Перегорнути сторінку'), ALL(C1, F('partiu')))

rule('coquinho-abre', 'maritaca', 'coquinho', t("""Crac. O coquinho desiste. Você come a parte boa, deixa cair a casca na cabeça de alguém e se sente um pássaro completo, por uns quatro minutos.
(É assim que se joga: primeiro quem age, depois em quê.)""", """Хрусь. Кокосик здається. Ти з'їдаєш усе смачне, шкаралупа падає комусь на голову, і хвилини чотири ти почуваєшся цілком щасливим птахом.
(Так і грають: спершу хто діє, потім із чим.)"""), [SET(coquinho_aberto=True)], NOT(F('coquinho-aberto')), t('Já não tem mais nada aí dentro. Você confere de novo, por garantia.', 'Там уже нічого нема. Ти перевіряєш ще раз, про всяк випадок.'))
rule('fenda-curta', 'maritaca', 'fenda', t("""Você enfia o bico. Não chega. Tenta de cabeça para baixo. Não chega. Enfia a pata até o ombro e também não chega. O bico é forte, mas é curto, e a coisa brilha lá do fundo com a maior calma.
Fica para outro dia. Tem ficado para outro dia há anos.""", """Ти встромляєш дзьоб. Не дістає. Пробуєш униз головою. Не дістає. Засовуєш лапу аж по плече, і теж не дістає. Дзьоб міцний, але короткий, а воно собі блищить на дні, спокійнісіньке.
Іншим разом. Уже багато років усе іншим разом."""), [SET(fenda_tentada=True)], ALL(C1, NOT(F('fenda-tentada'))))
say('fenda-de-novo', 'maritaca', 'fenda', t('O bico continua do mesmo tamanho.', 'Дзьоб за цей час не виріс.'), NOT(F('argolas-fora')))
say('bando-grita', 'maritaca', 'bando', t('Você entra na conversa. Agora são todos falando e mais um.', 'Ти встрягаєш у розмову. Тепер говорять усі та ще один.'))
for a in ('voar-norte', 'voar-sul', 'voar-longe'):
    rule('voo1-' + a, 'fazer', a, t("""Você voa a manhã inteira, com vento nas asas e um plano na cabeça. Pousa cansado, satisfeito, e olha em volta. É a mesma árvore.""",
      """Ти летиш цілий ранок, вітер у крилах і план у голові. Сідаєш, утомлений і задоволений, озираєшся. Те саме дерево."""), [SET(voos=1)], F('voos', 0))
    rule('voo2-' + a, 'fazer', a, t("""Desta vez você capricha e vai muito mais longe. Passa um rio, passa outro, que por sinal era o mesmo. Pousa. A mesma árvore, o mesmo galho, a mesma conversa pela metade.""",
      """Цього разу ти стараєшся й летиш куди далі. Минаєш річку, потім другу, яка виявляється тією самою. Сідаєш. Те саме дерево, та сама гілка, та сама недоговорена розмова."""), [SET(voos=2)], F('voos', 1))
    rule('voo3-' + a, 'fazer', a, t("""Voou para o norte e chegou à mesma árvore. Voou para o sul e chegou à mesma árvore. Na sua idade, muita gente chama isso de lar. Você chama de segunda-feira.
Faz tempo que você corre atrás do próprio rabo, e ele, justiça seja feita, corre bem. Só que hoje você olha o horizonte de outro jeito.""",
      """Летів на північ і прилетів до того самого дерева. Летів на південь і прилетів до того самого дерева. У твоєму віці багато хто зве це домом. Ти звеш це понеділком.
Ти давно ганяєшся за власним хвостом, і він, правду кажучи, бігає добре. Та сьогодні ти дивишся на обрій інакше."""), [SET(voos=3)], F('voos', 2))
PT_FIM = ("""O bando para de falar. É a primeira vez, e dura pouco, mas você vai se lembrar desse silêncio por muito tempo.
Vai custar caro. Você sabe, eles sabem, ninguém faz a conta em voz alta. Então você abre as asas e, em vez de dar a volta, segue reto.""",
"""Зграя замовкає. Уперше в житті, і ненадовго, але цю тишу ти пам'ятатимеш довго.
Це дорого коштуватиме. Ти знаєш, вони знають, і ніхто не рахує вголос. Тоді ти розправляєш крила й цього разу не звертаєш по колу, а летиш прямо.""")
rule('parte', 'fazer', 'partir', V(
 (F('fenda-tentada'), t(*PT_FIM)),
 (None, t('Antes de ir, você tenta alcançar a coisa que brilha na fenda. O bico é curto. Fica aí, então.\n' + PT_FIM[0],
          'Перед дорогою ти ще пробуєш дістати те, що блищить у щілині. Дзьоб закороткий. Хай лежить.\n' + PT_FIM[1]))), [SET(partiu=True)])
rule('p1', 'fazer', 'pagina-1', '', [{'goto': 'ninho'}])
A1 = ALL(AT('arvore'), C1)
hint('h-coq', ALL(A1, NOT(F('coquinho-aberto'))), t('Ninguém parte em jejum.', 'Натще ніхто не вирушає.'), t('O coquinho está fechado, e ele tem um bico.', 'Кокосик закритий, а в нього є дзьоб.'), t('Toque em MARITACA e depois em coquinho.', 'Торкнися кнопки ПАПУГА, а потім слова «кокосик».'))
hint('h-voo', ALL(A1, NOT(F('voos', 3))), t('Tanto céu, e ele aí parado.', 'Стільки неба, а він сидить.'), t('Experimente voar. Para qualquer lado.', 'Спробуй полетіти. Куди завгодно.'), t('Voe três vezes. A direção não importa, e é esse o problema dele.', 'Полети тричі. Напрямок не має значення, у цьому й біда.'))
hint('h-partir', A1, t('Agora ele já sabe.', 'Тепер він уже знає.'), t('Há um botão novo.', "З'явилася нова кнопка."), t('Toque em PARTIR e vire a página.', 'Торкнися кнопки ВИРУШИТИ й перегорни сторінку.'))

# ========================================================== II. ninho da leleka
fl('galho-posto', 'levantou-voo')
loc('ninho', t('O ninho da leleka', 'Гніздо лелеки'), [{'when': F('galho-posto'), 'art': 'ninho-inverno'}, {'art': 'ninho'}], V(
 (F('levantou-voo'), t('O ninho ficou lá embaixo, cada vez menor, enchendo-se de neve.', 'Гніздо лишилося внизу, щораз менше, і його засипало снігом.')),
 (F('galho-posto'), t('O amarelo foi embora. A neve cai atravessada e o ninho já está meio coberto. Na borda, a trouxinha espera, pronta.', 'Жовте зникло. Сніг летить навскоси, гніздо вже наполовину засипане. На краю чекає клуночок, готовий у дорогу.')),
 (None, t("""Muito longe dali, onde os girassóis são mais altos que as cercas, você é uma leleka: uma cegonha, em bom português. Pernas compridas, bico comprido e quase nenhuma voz. Quando quer dizer alguma coisa, bate o bico.
O ninho fica no telhado, em cima de uma roda velha de carroça. Dizem que casa com ninho de leleka tem sorte. Você nunca comentou, mas concorda. É fim de verão, e falta um galho no lado esquerdo.""",
 """Далеко звідти, де соняшники вищі за тини, ти лелека. Довгі ноги, довгий дзьоб і майже ніякого голосу. Коли хочеш щось сказати, клекочеш.
У словнику лелека чоловічого роду. Ця словника не читала.
Гніздо на даху, на старому колесі від воза. Кажуть, у хаті, де живе лелека, буде щастя. Ти цього ніколи не обговорювала, але згодна. Кінець літа, і ліворуч бракує однієї гілки."""))), ['olhar', 'leleka', 'dica'])
N0 = NOT(F('galho-posto'))
item('galho-ninho', 'ninho', t('galho', 'гілка'), t('Um galho direito, com folhas ainda. Escolhido entre muitos, porque você é exigente.', 'Рівна гілка, ще з листям. Обрана з багатьох, бо ти вимоглива.'), N0)
item('ninho-dela', 'ninho', t('ninho', 'гніздо'), V(
 (F('galho-posto'), t('Anos de galhos, um por um. A neve não pergunta quantos.', 'Роки й роки, гілка за гілкою. Сніг не питає, скільки їх.')),
 (None, t('Grande, redondo e em ordem. Todo ano você volta para ele.', 'Велике, кругле, доглянуте. Ти щороку вертаєшся саме сюди.'))))
item('girassois', 'ninho', t('girassóis', 'соняшники'), V(
 (F('galho-posto'), t('De cabeça baixa, cinzentos. Mas a semente já amadureceu, e semente é teimosa.', 'Похилені, сірі. Але насіння вже достигло, а насіння вперте.')),
 (None, t('Olham todos para o mesmo lado, como quem espera uma visita.', 'Усі дивляться в один бік, наче чекають гостей.'))))
act('voar-embora', 'ninho', t('Levantar voo', 'Злетіти'), ALL(F('galho-posto'), NOT(F('levantou-voo'))))
act('pagina-2', 'ninho', t('Virar a página', 'Перегорнути сторінку'), F('levantou-voo'))
rule('poe-galho', 'leleka', 'galho-ninho', t("""Você encaixa o galho no lado esquerdo, recua um passo, inclina a cabeça e encaixa de novo, dois dedos mais para dentro. Agora sim.
Todo inverno, até aquele, tinha tido um fim marcado. As cegonhas sabiam a data de cor.
Esse chegou fora de hora. Veio com um barulho que não era de vento, e o céu mudou de cor de um lado ao outro. Quando a neve começou a cair dentro do ninho, você entendeu que ele já não era seu.""",
 """Ти вплітаєш гілку ліворуч, відступаєш на крок, схиляєш голову і вплітаєш ще раз, на два пальці глибше. Отепер добре.
Кожна зима досі мала свій кінець. Лелеки знали цю дату напам'ять.
Ця прийшла не в свій час. Прийшла з гуркотом, який не був вітром, і небо змінило колір від краю до краю. Коли сніг почав падати просто в гніздо, ти зрозуміла: воно вже не твоє."""), [SET(galho_posto=True)])
say('ninho-arruma', 'leleka', 'ninho-dela', t('Você alisa uma vareta que já estava lisa. É só para encostar nela.', 'Ти пригладжуєш паличку, яка й так лежала рівно. Просто щоб торкнутися.'))
say('girassol-toca', 'leleka', 'girassois', V(
 (F('galho-posto'), t('O que coube já está guardado na trouxinha. Você confere mesmo assim.', 'Що вмістилося, те вже в клуночку. Ти все одно перевіряєш.')),
 (None, t('Você bate o bico para os girassóis. Eles balançam, educados.', 'Ти клекочеш до соняшників. Вони чемно хитаються.'))))
rule('sobe', 'fazer', 'voar-embora', t("""Não havia o que salvar com o bico. Você pegou a trouxinha, amarrada com um fio vermelho, e subiu.
No telhado do outro lado do campo, duas cegonhas velhas ficaram, e você voou olhando para trás até não dar mais para vê-las.""",
 """Дзьобом тут уже нічого не врятувати. Ти взяла клуночок, зав'язаний червоною ниткою, і знялася вгору.
На даху по той бік поля лишилися двоє старих лелек, і ти летіла, озираючись, доки могла їх бачити."""), [SET(levantou_voo=True)])
rule('p2', 'fazer', 'pagina-2', '', [{'goto': 'estrada'}])
hint('h-galho', ALL(AT('ninho'), N0), t('Falta um detalhe naquele ninho, e ela não descansa.', 'У тому гнізді бракує дрібниці, і їй не спиться.'), t('O galho ainda não está no lugar.', 'Гілка ще не на своєму місці.'), t('Toque em LELEKA e depois em galho.', 'Торкнися кнопки ЛЕЛЕКА, а потім слова «гілка».'))
hint('h-voo2', AT('ninho'), t('Aqui não há resposta certa. Só há ir.', 'Тут немає правильної відповіді. Можна тільки летіти.'), t('A trouxinha já está pronta.', 'Клуночок уже готовий.'), t('Toque em LEVANTAR VOO e vire a página.', 'Торкнися кнопки ЗЛЕТІТИ й перегорни сторінку.'))

fl('trouxinha-salva', 'no-tentado')
loc('estrada', t('A estrada branca', 'Біла дорога'), 'estrada', V(
 (F('trouxinha-salva'), t('A estrada continua branca e continua comprida. A trouxinha está com você.', 'Дорога так само біла й так само довга. Клуночок із тобою.')),
 (None, t("""As asas cansam antes da vontade, e você segue um pedaço a pé. Uma rajada arranca a trouxinha do seu bico e a joga longe, onde a neve engoliria qualquer bicho menor.
A estrada vai reto e não oferece opinião.""", """Крила втомлюються раніше за тебе, і далі ти йдеш пішки. Порив вітру вихоплює клуночок із дзьоба й кидає далеко, туди, де сніг проковтнув би будь-кого меншого.
Дорога йде прямо і нічого не радить."""))), ['olhar', 'leleka', 'dica'])
item('trouxinha-longe', 'estrada', t('trouxinha', 'клуночок'), t('Lá adiante, no meio da neve funda. O fio vermelho aparece de longe. Ainda bem que você gosta de vermelho.', 'Он там, серед глибокого снігу. Червону нитку видно здалеку. Добре, що ти любиш червоне.'), NOT(F('trouxinha-salva')))
item('neve', 'estrada', t('neve', 'сніг'), t('Funda. Uma maritaca, por exemplo, sumiria aí dentro. Você não sabe por que pensou numa maritaca. Nunca viu uma.', 'Глибокий. Папуга, наприклад, тут би зник. Ти не знаєш, чому подумала про папугу. Папуг ти ніколи не бачила.'))
item('trouxinha', NONE, t('trouxinha', 'клуночок'), V(
 (F('no-tentado'), t('Um pano bordado, um fio vermelho e um nó que não cede ao bico comprido. O que há dentro, só ela sabe.', 'Вишита хустина, червона нитка і вузол, що не піддається довгому дзьобові. Що всередині, знає тільки лелека.')),
 (None, t('Um pano bordado, fechado com um fio vermelho. O frio apertou o nó.', "Вишита хустина, зав'язана червоною ниткою. Від морозу вузол затягнувся."))), NOT(ANY(AT('ninho'))))
act('seguir', 'estrada', t('Seguir viagem', 'Іти далі'), F('trouxinha-salva'))
rule('pega-trouxinha', 'leleka', 'trouxinha-longe', t("""Uma perna, depois a outra, levantando os joelhos como quem atravessa um rio. A neve que cobriria outro bicho, em você, mal passa do joelho. Você apanha a trouxinha, sacode e volta.
É uma vitória pequena, mas é sua.
O nó, com o gelo, apertou de vez. Você tenta. O bico é comprido, bom para alcançar o fundo das coisas e péssimo para miudezas. O nó nem se mexe. Alguém poderia ajudar, se houvesse alguém, e se você soubesse pedir.""", """Одна нога, потім друга, високо піднімаючи коліна, наче через річку. Іншому тут було б по шию, а тобі ледве вище коліна. Ти береш клуночок, обтрушуєш і вертаєшся.
Перемога маленька, але твоя.
Вузол на морозі затягнувся намертво. Ти пробуєш. Дзьоб довгий, ним добре діставати з глибини, а для дрібного він не годиться. Вузол і не ворухнувся. Хтось міг би допомогти, якби тут хтось був і якби ти вміла просити."""), [SET(trouxinha_salva=True, no_tentado=True), {'move': {'trouxinha': INV}}])
say('no-falha', 'leleka', 'trouxinha', t('O nó continua fazendo o que os nós fazem.', 'Вузол далі робить те, що роблять вузли.'), AT('estrada'))
rule('segue', 'fazer', 'seguir', '', [{'goto': 'rua'}])
hint('h-neve', ALL(AT('estrada'), NOT(F('trouxinha-salva'))), t('Para que servem pernas daquele tamanho?', 'Навіщо, по-твоєму, такі довгі ноги?'), t('A trouxinha caiu na neve funda, e neve funda não é problema para ela.', 'Клуночок упав у глибокий сніг, а для неї глибокий сніг не біда.'), t('Toque em LELEKA e depois em trouxinha.', 'Торкнися кнопки ЛЕЛЕКА, а потім слова «клуночок».'))
hint('h-seguir', AT('estrada'), t('O nó não vai ceder hoje. Nem precisa.', 'Вузол сьогодні не піддасться. І не треба.'), t('A estrada está esperando.', 'Дорога чекає.'), t('Toque em SEGUIR VIAGEM.', 'Торкнися кнопки ІТИ ДАЛІ.'))
