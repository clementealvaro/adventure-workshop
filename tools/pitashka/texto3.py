# Minha Pitashka: capítulo V, créditos e capítulo VI (executado por gen.py).

# ====================================================== V. dois voos, um ninho
fl('passou')
POR = AT('porteira')
loc('porteira', t('Dois voos, um ninho', 'Два польоти, одне гніздо'), 'porteira', V(
 (F('passou'), t('A porteira está aberta, e alguém já trouxe café.', 'Ворота відчинені, і хтось уже приніс каву.')),
 (None, t("""Brasil, outubro. Terra vermelha, céu cor-de-rosa e uma porteira. Em cima da porteira, quarenta maritacas falando ao mesmo tempo.
Nenhuma delas viu uma cegonha antes, e todas têm uma teoria. Nenhuma sai da frente. A leleka se lembra de uma certa fileira de pescoços compridos, numa porta de hostel, e acha justo.""", """Бразилія, жовтень. Червона земля, рожеве небо й ворота. На воротах сорок папуг, і всі говорять водночас.
Лелеки ніхто з них зроду не бачив, і в кожного своя теорія. Пропускати ніхто не збирається. Лелека згадує один ряд довгих ший у дверях гостелу й визнає, що це справедливо."""))), ALLV)
item('bando-porteira', 'porteira', t('bando', 'зграя'), V((F('passou'), t('Quarenta melhores amigos dela.', 'Сорок її найкращих друзів.')), (None, t('Tios, primos, vizinhos. A mesma conversa de quando ele partiu, no mesmo ponto.', 'Дядьки, кузени, сусіди. Та сама розмова, що й тоді, коли він полетів, і на тому самому місці.'))))
item('porteira-obj', 'porteira', t('porteira', 'ворота'), t('Sem tranca. O que fecha a passagem são os parentes.', 'Без засува. Прохід закриває рідня.'))
BP = ['bando-porteira', 'porteira-obj']
say('bando-m', 'maritaca', BP, V((F('passou'), t('Ele abraça todo mundo de novo.', 'Він знову всіх обіймає.')), (None, t('A maritaca explica. Explica a Irlanda, o frio, o strogonoff, tudo junto e aos gritos. O bando responde aos gritos. Agora são quarenta e um.', 'Папуга пояснює. Про Ірландію, про холод, про бефстроганов, усе разом і криком. Зграя відповідає криком. Тепер їх сорок один.'))))
say('bando-l', 'leleka', BP, V((F('passou'), t('Ela já é da casa.', 'Вона вже своя.')), (None, t('Ela bate o bico, educada. O bando acha o som interessantíssimo e tenta imitar, todos ao mesmo tempo. Piorou. Ela vai precisar falar a língua deles.', 'Вона чемно клацає дзьобом. Зграї цей звук страшенно подобається, і всі намагаються його повторити, водночас. Стало гірше. Треба говорити їхньою мовою.'))))
say('bando-j', 'juntos', BP, V((F('passou'), t('A foto sai tremida, com quarenta bicos na frente.', 'Фото виходить розмите, і спереду сорок дзьобів.')), (None, t('Os dois avançam de asas dadas. O bando faz “oooh” e não sai do lugar.', 'Обоє йдуть уперед крило в крило. Зграя каже «о-о-о» і не рухається з місця.'))))
rule('opa-l', 'leleka', 'p-opa', t("""A leleka dá um passo à frente, levanta o pescoço inteiro, espera uma brecha que não vem, e diz assim mesmo:
— Opa, bão?
Fez-se um silêncio que aquele bando não fazia desde o eclipse.
Uma casca de coquinho caiu no chão, e todo mundo ouviu. Então a mais velha se inclina para a do lado e declara, comovida:
— É da família.
Depois ofereceram café.""", """Лелека робить крок уперед, випростує шию на всю довжину, чекає паузи, якої не буде, і все одно каже:
— Opa, bão?
Запала тиша, якої ця зграя не знала від часів сонячного затемнення.
На землю впала шкаралупа, і всі це почули. Тоді найстарша нахиляється до сусідки й розчулено оголошує:
— Наша.
А потім їй запропонували кави."""), [SET(passou=True)], ALL(POR, NOT(F('passou'))))
say('opa-l2', 'leleka', 'p-opa', t('— Opa, bão? — repete ela, por prazer. Quarenta vozes respondem: — Bão!', '— Opa, bão? — повторює вона, бо подобається. Сорок голосів відповідають: — Bão!'), POR)
say('opa-m', 'maritaca', 'p-opa', t('— Opa, bão? — diz a maritaca. — Bão — respondem quarenta, e continuam a conversa. Vindo dele, ninguém nem repara. Tem que sair de outro bico.', '— Opa, bão? — каже папуга. — Bão, — відповідають сорок голосів і далі балакають. Від нього цього ніхто й не помічає. Треба, щоб це сказав інший дзьоб.'), POR)
say('opa-j', 'juntos', 'p-opa', t('Se os dois disserem juntos, só vão ouvir o dele. Melhor ela sozinha.', 'Якщо сказати разом, почують тільки його. Хай краще вона сама.'), POR)
act('entrar-quintal', 'porteira', t('Entrar no quintal', "Зайти на подвір'я"), F('passou'))
rule('p8', 'fazer', 'entrar-quintal', '', [SET(festa=True), {'goto': 'quintal'}])
hint('h-opa', ALL(POR, NOT(F('passou'))), t('Isso se resolve com educação. Educação brasileira.', 'Тут допоможе ввічливість. Бразильська.'), t('Ela treinou uma noite inteira para este momento.', 'Вона тренувалася цілу ніч саме для цього.'), t('Toque em LELEKA e depois em “Opa, bão?”.', 'Торкнися кнопки ЛЕЛЕКА, а потім «Opa, bão?».'))
hint('h-p8', POR, t('Estão chamando.', 'Кличуть.'), t('A festa é lá dentro.', "Свято там, на подвір'ї."), t('Toque em ENTRAR NO QUINTAL.', "Торкнися кнопки ЗАЙТИ НА ПОДВІР'Я."))

fl('ouviu-velho', 'poc-festa', 'trocaram')
QUI = AT('quintal')
loc('quintal', t('O quintal em festa', "Свято на подвір'ї"), 'quintal', V(
 (F('trocaram'), t('A festa vai longe. Ninguém olha as horas.', 'Свято триватиме довго. На годинник ніхто не дивиться.')),
 (F('argolas-fora'), t('O velho terminou de contar, e o quintal está olhando para os dois. As argolas estão com eles.', "Старий закінчив розповідь, і все подвір'я дивиться на цих двох. Кільця в них.")),
 (F('ouviu-velho'), t('O velho parou bem no meio de uma frase. Diz que falta uma coisa, e olha para a árvore antiga.', 'Старий зупинився посеред речення. Каже, що чогось бракує, і дивиться на старе дерево.')),
 (None, t("""A mesa comprida, as bandeirinhas, a família inteira. Pão de queijo do lado de pelmeni, como se sempre tivessem morado na mesma toalha.
Em cima de um caixote, um pássaro velho limpa a garganta. Você conhece esse pigarro. É ele quem está contando esta história desde o começo.
Atrás do quintal está a árvore.""", """Довгий стіл, прапорці, вся родина. Сирні булочки поруч із пельменями, наче вони зроду жили на одній скатертині.
На ящику старий птах прочищає горло. Ти знаєш цей кашель. Це він розповідає цю історію від самого початку.
За подвір'ям стоїть дерево."""))), ALLV)
item('velho', 'quintal', t('o velho', 'старий'), t('Um pássaro velho, de sobrancelha branca. Família. Conta histórias como quem serve comida: olhando se todo mundo tem.', 'Старий птах із білими бровами. Рідня. Розповідає так, як накладають їжу: дивиться, чи всім вистачило.'))
item('mesa-festa', 'quintal', t('mesa', 'стіл'), t('Pão de queijo, pelmeni, café. Alguém já pôs um dentro do outro para ver o que dava. Deu certo.', 'Сирні булочки, пельмені, кава. Хтось уже запхав одне в друге, щоб подивитися, що буде. Вийшло смачно.'))
item('argolas', NONE, t('argolas', 'кільця'), t('Duas, uma presa na outra. Põem-se argolas em cegonha para saber se ela volta. Em maritaca, que se saiba, é a primeira vez.', 'Два, одне зчеплене з другим. Лелекам надягають кільця, щоб знати, чи вони повернуться. Папузі, наскільки відомо, вперше.'), ANY(QUI, AT('arvore')))
act('ouvir-velho', 'quintal', t('Ouvir o velho', 'Послухати старого'), NOT(F('ouviu-velho')))
rule('ouve', 'fazer', 'ouvir-velho', t("""O quintal se cala, aos poucos, do fundo para a frente.
O velho conta de duas aves que partiram de seus ninhos e voaram para longe, cada qual com seus motivos e pagando seus preços, até um território novo e desconhecido para as duas. Conta sem pressa. Conta olhando para eles.
A maritaca, que já ouviu mil histórias e interrompeu todas, não interrompe. A leleka não entende todas as palavras, e entende a história.
No fim, o velho para no meio de uma frase e pigarreia. Falta uma coisa, diz, e aponta o bico para a árvore.""", """Подвір'я стихає поволі, від задніх рядів до передніх.
Старий розповідає про двох птахів, які покинули свої гнізда й полетіли далеко, кожен зі своєї причини, і кожен заплатив свою ціну, аж до нового краю, незнайомого для обох. Розповідає без поспіху. Розповідає і дивиться на них.
Папуга за життя чув тисячу історій і кожну перебив. Цю не перебиває. Лелека розуміє не всі слова, а історію розуміє.
Наприкінці старий замовкає посеред речення й відкашлюється. Чогось бракує, каже він і показує дзьобом на дерево."""), [SET(ouviu_velho=True)])
act('ir-arvore', 'quintal', t('Ir até a árvore', 'Піти до дерева'), ALL(F('ouviu-velho'), NOT(F('argolas-fora'))))
rule('p9', 'fazer', 'ir-arvore', '', [{'goto': 'arvore'}])
act('voltar-festa', 'arvore', t('Voltar para a festa', 'Повернутися на свято'), F('festa'))
rule('p10', 'fazer', 'voltar-festa', '', [{'goto': 'quintal'}])
rule('tira-argolas', 'leleka', 'fenda', t("""— Curto — diz a maritaca, apontando para o próprio bico. — A vida toda.
A leleka olha para a fenda. Olha para ele. E desce o bico comprido até o fundo, sem esforço nenhum, como quem apanha uma coisa que deixou cair ontem.
Sai uma argola dourada. E, presa nela, sai outra.
Ele passou anos olhando aquele brilho e achando que era um só. Eram duas o tempo todo.
Antes de descer, ela escolhe um galho da árvore, bem direito, e o leva junto. Leleka não sai de uma árvore sem um galho.""", """— Короткий, — каже папуга й показує на свій дзьоб. — Усе життя.
Лелека дивиться на щілину. Дивиться на нього. І опускає довгий дзьоб аж на дно, зовсім легко, наче підбирає те, що впустила вчора.
З'являється золоте кільце. А за ним, зчеплене з першим, друге.
Стільки років він дивився на той блиск і думав, що там щось одне. А їх увесь час було двоє.
Перш ніж спуститися, вона вибирає на дереві гілку, дуже рівну, і забирає із собою. Лелека ніколи не йде від дерева без гілки."""), [SET(argolas_fora=True), {'move': {'argolas': INV}}], ALL(F('festa'), NOT(F('argolas-fora'))))
say('fenda-dois', 'juntos', 'fenda', t('Dois bicos não cabem na fenda. O comprido cabe.', 'Два дзьоби в щілину не влізуть. Довгий влізе.'), ALL(F('festa'), NOT(F('argolas-fora'))))
say('fenda-vazia', ['maritaca', 'leleka', 'juntos'], 'fenda', t('Vazia. Espiam assim mesmo.', 'Порожньо. Але зазирнути треба.'))
rule('poc-na-mesa', 'maritaca', 'mesa-festa', t("""A maritaca estica a pata para um pelmeni, antes da hora.
— Pocaraio! — diz a leleka.
O quintal inteiro para de mastigar. Uma tia tapa os ouvidos de um filhote. O velho engasga com o café.
— Calma, gente — diz ele, de asas abertas. — Eu explico.
E desta vez é ele quem explica, com a colher de pau.""", """Папуга зарано тягнеться по пельмень.
— Покараю! — каже лелека.
Усе подвір'я перестає жувати. Одна тітка затуляє вуха пташеняті. Старий захлинається кавою.
— Спокійно, люди, — каже папуга, розкинувши крила. — Я поясню.
І цього разу пояснює він, із дерев'яною ложкою."""), [SET(poc_festa=True)], NOT(F('poc-festa')), t('Agora ele espera ela olhar para o outro lado. Ela nunca olha para o outro lado.', 'Тепер він чекає, поки вона відвернеться. Вона ніколи не відвертається.'))
say('mesa-l', ['leleka', 'juntos'], 'mesa-festa', t('Um pão de queijo, um pelmeni, um pão de queijo. Alguém está sempre enchendo o prato dela.', 'Сирна булочка, пельмень, сирна булочка. Хтось постійно підкладає їй у тарілку.'))
say('velho-x', ['maritaca', 'leleka', 'juntos'], 'velho', V((F('trocaram'), t('O velho está sentado agora, com um pão de queijo na pata, muito satisfeito com o próprio trabalho.', 'Старий уже сидить із сирною булочкою в лапі, дуже задоволений своєю роботою.')), (F('ouviu-velho'), t('Ele espera. Tem prática nisso.', 'Він чекає. Чекати він уміє.')), (None, t('Ele está quase começando. É só ouvir.', 'Він от-от почне. Лишилося послухати.'))))
rule('troca-argolas', 'juntos', 'argolas', t("""A leleka segura uma, a maritaca segura a outra, e por um momento as duas argolas continuam presas entre si, e eles também.
Então, com um jeitinho de bico curto e um jeitinho de bico comprido, elas se soltam. Uma para a perna dela. Outra para a perna dele, que tem quatro centímetros, e serviu.
O velho termina a frase. Ninguém escuta o fim, porque quarenta maritacas gritam ao mesmo tempo. No meio da gritaria ela bate o bico, e pela primeira vez o bando inteiro entra no ritmo.""", """Лелека тримає одне, папуга друге, і якусь мить обидва кільця ще зчеплені, і ці двоє теж.
Тоді трохи хисту короткого дзьоба, трохи хисту довгого, і вони розчіпляються. Одне їй на ногу. Друге йому на ногу, на ту саму, чотири сантиметри, і воно якраз.
Старий договорює речення. Кінця ніхто не чує, бо сорок папуг кричать водночас. Посеред того крику вона клекоче, і вперше вся зграя потрапляє в ритм."""), [SET(trocaram=True), {'move': {'argolas': NONE}}], QUI, t('Aqui não. Tem gente lá embaixo esperando para ver.', 'Не тут. Унизу чекають, щоб побачити.'))
say('argola-um', ['maritaca', 'leleka'], 'argolas', t('Uma está presa na outra. Sozinho não dá.', 'Вони зчеплені. Самому не впоратися.'))
act('pagina-9', 'quintal', t('Virar a página', 'Перегорнути сторінку'), F('trocaram'))
rule('p11', 'fazer', 'pagina-9', '', [{'goto': 'creditos'}])
hint('h-velho', ALL(QUI, NOT(F('ouviu-velho'))), t('Eu estou aqui em cima do caixote, caso não tenham notado.', 'Я тут, на ящику, якщо хтось не помітив.'), t('Parem de comer um minuto.', 'Хвилинку не жуйте.'), t('Toque em OUVIR O VELHO. Sou eu.', 'Торкнися кнопки ПОСЛУХАТИ СТАРОГО. Це я.'))
hint('h-arv', ALL(QUI, NOT(F('argolas-fora'))), t('Ficou uma coisa para trás, no começo da história.', 'Дещо лишилося ще на початку історії.'), t('Lembra do que brilhava?', "Пам'ятаєш, що там блищало?"), t('Toque em IR ATÉ A ÁRVORE.', 'Торкнися кнопки ПІТИ ДО ДЕРЕВА.'))
hint('h-fenda', ALL(AT('arvore'), F('festa'), NOT(F('argolas-fora'))), t('O bico dele não cresceu.', 'Його дзьоб не виріс.'), t('Mas agora ele não veio sozinho.', 'Але тепер він прийшов не сам.'), t('Toque em LELEKA e depois em fenda.', 'Торкнися кнопки ЛЕЛЕКА, а потім слова «щілина».'))
hint('h-volta-festa', AT('arvore'), t('Estão esperando por eles.', 'На них чекають.'), t('No quintal.', "На подвір'ї."), t('Toque em VOLTAR PARA A FESTA.', 'Торкнися кнопки ПОВЕРНУТИСЯ НА СВЯТО.'))
hint('h-troca', ALL(QUI, NOT(F('trocaram'))), t('Vocês é que sabem. Os dois.', 'Ви самі знаєте. Обоє.'), t('Uma argola está presa na outra.', 'Одне кільце зчеплене з другим.'), t('Toque em OS DOIS e depois em argolas.', 'Торкнися кнопки РАЗОМ, а потім слова «кільця».'))
hint('h-p11', QUI, t('Pronto. Contei tudo.', 'От і все. Я розповів усе.'), t('Eu acho.', 'Мабуть.'), t('Vire a página.', 'Перегорни сторінку.'))

# ============================================================== créditos falsos
loc('creditos', t('Minha Pitashka', 'Моя Піташка'), 'creditos', t("""Uma história de dois pássaros, contada por um pássaro velho, num quintal, em outubro.
DICIONÁRIO DO NINHO
Ruim: o contrário de bom.
Pohano: a mesma coisa, com sotaque.
Pocaraio: eu vou castigar. Nunca castigou.
Opa, bão?: abre qualquer porta.
Yes, cold: sim.
Pitashka: ela.
Se alguma palavra saiu torta, em qualquer das línguas, a culpa é do narrador. Ele também tem sotaque.
Para a minha pitashka.""", """Історія про двох птахів, яку розповів старий птах на одному подвір'ї, в жовтні.
СЛОВНИК ГНІЗДА
Ruim: погано.
Погано: те саме, тільки без акценту.
Покараю: ні разу не покарала.
Opa, bão?: відчиняє будь-які двері.
Yes, cold: так.
Піташка: я.
Якщо якесь слово вийшло криве, будь-якою з мов, винен оповідач. У нього теж акцент.
Моїй піташці."""), [], curtain=8000)
act('olhar-fim', 'creditos', t('Olhar', 'Глянути'))
rule('p12', 'fazer', 'olhar-fim', '', [{'goto': 'montanha'}])

# ======================================================= VI. além das montanhas
POS = ['pos-galho', 'pos-fio', 'pos-argolas', 'pos-dicionario', 'pos-sementes']
fl(*POS)
fl('nevou')
TUDO = ALL(*[F(p) for p in POS])
loc('montanha', t('Além das montanhas', 'За горами'), [{'when': ANY(*[F(p) for p in POS[:4]]), 'art': 'montanha-ninho'}, {'art': 'montanha'}], V(
 (F('nevou'), t('Neva devagar. O ninho está pronto, menos um galho.', 'Поволі сніжить. Гніздо готове, крім однієї гілки.')),
 (ANY(*[F(p) for p in POS]), t('O ninho vai tomando jeito.', 'Гніздо потроху складається.')),
 (None, t("""O velho mentiu. A história não acabou.
Montanhas de todos os lados, um lago parado e uma árvore grande de galhos vazios. Dizem que, tempos atrás, as cegonhas sumiram deste lugar, e todo mundo achou que era para sempre. Depois voltaram. Hoje muitas nem vão embora no inverno.
Os dois chegam, pousam a bagagem e olham para cima. Ninguém tem mapa, ninguém tem pressa.""", """Старий сказав неправду. Історія не скінчилася.
Довкола гори, тихе озеро й велике дерево з порожніми гілками. Кажуть, колись лелеки звідси зникли, і всі думали, що назавжди. А потім вони повернулися. Тепер багато хто з них навіть на зиму не відлітає.
Обоє прилітають, кладуть клунки й дивляться вгору. Мапи немає, поспіху теж."""))), [])
def por(id, flag, label, text):
    act(id, 'montanha', label, NOT(F(flag)))
    rule('r-' + id, 'fazer', id, text, [{'set': {flag: True}}])
por('por-galho', 'pos-galho', t('Pôr o galho da árvore de lá', 'Покласти гілку з того дерева'), t('Este galho veio do outro lado do mar. Ela o encaixa no lado esquerdo, recua, inclina a cabeça e encaixa de novo, dois dedos mais para dentro. Agora sim.', 'Ця гілка приїхала з-за моря. Вона вплітає її ліворуч, відступає, схиляє голову і вплітає ще раз, на два пальці глибше. Отепер добре.'))
por('por-fio', 'pos-fio', t('Passar o fio vermelho', 'Протягнути червону нитку'), t('Ele se pendura de cabeça para baixo e trança o fio entre as varetas. O fio que fechava agora segura.', "Він звисає вниз головою і вплітає нитку між гілками. Раніше вона зав'язувала. Тепер тримає."))
por('por-argolas', 'pos-argolas', t('Pendurar as argolas', 'Повісити кільця'), t('Só enquanto trabalham, para não arranhar. Penduradas no mesmo galho, elas balançam e se encostam, com um som pequeno.', 'Лише на час роботи, щоб не подряпати. На одній гілці вони гойдаються й торкаються одне одного з тихим дзенькотом.'))
por('por-dicionario', 'pos-dicionario', t('Guardar o dicionário', 'Покласти словник'), t('Entre dois galhos, onde não molha e se alcança sem levantar. Ainda há muitas páginas em branco, e nesta terra falam mais umas quatro línguas.', 'Між двома гілками, де сухо й можна дістати не встаючи. Там іще багато порожніх сторінок, а в цьому краї говорять ще чотирма мовами.'))
por('plantar', 'pos-sementes', t('Plantar as sementes', 'Посадити насіння'), t('Onze buraquinhos ao pé da árvore. Ele cava, ela planta, ele cobre. Ele jura que são onze. Ela conta mesmo assim. São onze.', 'Одинадцять ямок під деревом. Він копає, вона садить, він загортає. Він присягається, що їх одинадцять. Вона все одно рахує. Одинадцять.'))
act('sentar', 'montanha', t('Sentar na borda do ninho', 'Сісти на край гнізда'), ALL(TUDO, NOT(F('nevou'))))
rule('neva', 'fazer', 'sentar', t("""A neve começou de tarde. A leleka olhou para o sul, por costume, e depois olhou para a árvore.
A maritaca não disse nada. Quem conhece maritaca sabe o que isso quer dizer: elas gritam em qualquer lugar do mundo, e só ficam quietas perto do ninho.""", """Надвечір пішов сніг. Лелека за звичкою глянула на південь, а потім глянула на дерево.
Папуга нічого не сказав. Хто знає марітак, той розуміє, що це означає: вони галасують по всьому світу, а стихають тільки біля гнізда."""), [SET(nevou=True)])
act('ficar', 'montanha', t('Ficar', 'Лишитися'), F('nevou'))
rule('fica', 'fazer', 'ficar', '', [{'end': 'ninho-novo'}])
ENDINGS = {'ninho-novo': dict(title=t('Um galho ainda estava vazio', 'Одна гілка ще була порожня'), art='final', text=t('Deixaram assim.', 'Так і лишили.'))}
