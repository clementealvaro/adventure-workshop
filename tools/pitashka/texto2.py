# Minha Pitashka: capítulos III e IV (executado por gen.py).

# ============================================================ III. ilha esmeralda
fl('ele-falou', 'ela-acenou')
RUA1 = ALL(F('ele-falou'), F('ela-acenou'))
loc('rua', t('A ilha esmeralda', 'Смарагдовий острів'), 'rua', V(
 (RUA1, t('Os dois estão agora do mesmo lado da rua. A porta do restaurante solta um cheiro quente cada vez que abre.', 'Тепер обоє стоять по один бік вулиці. Щоразу, як відчиняються двері ресторану, звідти пахне теплом.')),
 (None, t("""Ennis, Irlanda, janeiro. A chuva desce de lado, por hábito, e o frio está a um passo de virar gelo.
De um lado da rua treme uma maritaca. Do outro, uma leleka finge que não treme. Cegonha por aqui é raridade; em maritaca, nem o carteiro acredita. Ninguém na calçada comenta nada, por educação, e os dois se reconhecem por eliminação.
(Daqui em diante você joga com os dois. Escolha quem age: MARITACA, LELEKA ou OS DOIS.)""",
 """Енніс, Ірландія, січень. Дощ за звичкою падає навскіс, і ще трохи, то й візьметься льодом.
По один бік вулиці тремтить папуга. По другий лелека вдає, що не тремтить. Лелеки тут рідкість, а в папугу не вірить навіть листоноша. Перехожі нічого не кажуть, бо виховані, і ці двоє впізнають одне одного методом виключення.
(Відтепер ти граєш за обох. Обирай, хто діє: ПАПУГА, ЛЕЛЕКА чи РАЗОМ.)"""))), ALLV)
item('ela', 'rua', t('a leleka', 'лелека'), t('Alta, branca, enfeitada de azul e vermelho. Parece saber para onde está indo. Não sabe, mas o pescoço ajuda.', 'Висока, біла, у синіх і червоних візерунках. Здається, знає, куди йде. Не знає, але з такою шиєю переконливо.'))
item('ele', 'rua', t('a maritaca', 'папуга'), t('Verde, baixinho, com duas manchas vermelhas e nenhum casaco. Fala sozinho, em volume de feira, para se esquentar.', 'Зелений, низенький, дві червоні плями й жодного пальта. Говорить сам до себе, гучно, як на базарі, щоб зігрітися.'))
item('carteiro', 'rua', t('gente na calçada', 'перехожі'), t('Guarda-chuvas com pessoas embaixo. Uma delas olha para a cegonha, olha para a maritaca, olha para o relógio e aperta o passo.', 'Парасольки, а під ними люди. Хтось дивиться на лелеку, на папугу, на годинник і пришвидшує крок.'))
item('porta-restaurante', 'rua', t('restaurante', 'ресторан'), t('Uma porta verde, luz amarela e cheiro de comida. O lugar perfeito para dois nervosos.', 'Зелені двері, жовте світло, запах їжі. Чудове місце для двох знервованих.'))
act('entrar', 'rua', t('Entrar no restaurante', 'Зайти до ресторану'), RUA1)
rule('ele-oi', 'maritaca', 'ela', V(
 (F('ela-acenou'), t('— HELLO! — grita a maritaca, do outro lado da rua. Um guarda-chuva cai. A leleka, que já tinha cumprimentado, atravessa sem pressa.', '— HELLO! — кричить папуга через усю вулицю. У когось падає парасолька. Лелека, яка вже привіталася, неквапом переходить дорогу.')),
 (None, t('— HELLO! — grita a maritaca, do outro lado da rua. Um guarda-chuva cai. A leleka vira o pescoço devagar, por etapas, e procura de onde veio aquilo.', '— HELLO! — кричить папуга через усю вулицю. У когось падає парасолька. Лелека повертає шию поволі, частинами, і шукає, звідки це.'))), [SET(ele_falou=True)], NOT(F('ele-falou')), t('Mais um HELLO desses e chamam a polícia.', 'Ще одне таке HELLO, і викличуть поліцію.'))
rule('ela-aceno', 'leleka', 'ele', V(
 (F('ele-falou'), t('A leleka bate o bico duas vezes, de leve. Em bico de cegonha, isso é quase um discurso. A maritaca atravessa a rua sem olhar para os lados.', 'Лелека двічі тихенько клацає дзьобом. Для лелеки це майже промова. Папуга перебігає вулицю, не дивлячись на боки.')),
 (None, t('A leleka bate o bico duas vezes, de leve. Em bico de cegonha, isso é quase um discurso. Do outro lado, a maritaca para de tremer para prestar atenção.', 'Лелека двічі тихенько клацає дзьобом. Для лелеки це майже промова. По той бік вулиці папуга перестає тремтіти, щоб краще почути.'))), [SET(ela_acenou=True)], NOT(F('ela-acenou')), t('Ela já cumprimentou. Repetir seria se atirar.', 'Вона вже привіталася. Повторити було б занадто.'))
say('ele-espelho', 'maritaca', 'ele', t('A maritaca ajeita as penas. Pioram.', 'Папуга пригладжує пір\'я. Стає гірше.'))
say('ela-espelho', 'leleka', 'ela', t('A leleka confere as próprias pernas. As duas presentes.', 'Лелека перевіряє свої ноги. Обидві на місці.'))
say('rua-dois', 'juntos', ['ela', 'ele'], t('Ainda não são “os dois”. Falta um cumprimentar o outro.', 'Вони ще не «разом». Спершу хай привітаються.'), NOT(RUA1))
say('rua-porta', ['maritaca', 'leleka', 'juntos'], 'porta-restaurante', V(
 (NOT(RUA1), t('Entrar sozinho num restaurante, com essa companhia do outro lado da rua, seria um desperdício.', 'Зайти самому, коли по той бік вулиці така компанія? Шкода було б.')),
 (None, t('A porta está aberta. É só entrar.', 'Двері відчинені. Просто заходьте.'))))
rule('entra', 'fazer', 'entrar', '', [{'goto': 'restaurante'}])
hint('h-rua', ALL(AT('rua'), NOT(RUA1)), t('Alguém tem que começar. Os dois, aliás.', 'Хтось має почати. А краще обоє.'), t('Ele fala alto, ela bate o bico. Um para o outro.', 'Він кричить, вона клацає дзьобом. Одне до одного.'), t('Toque em MARITACA e em a leleka. Depois em LELEKA e em a maritaca.', 'Торкнися кнопки ПАПУГА і слова «лелека». Потім ЛЕЛЕКА і слова «папуга».'))
hint('h-entrar', AT('rua'), t('Está frio aí fora.', 'Надворі холодно.'), t('O restaurante está aberto.', 'Ресторан відчинений.'), t('Toque em ENTRAR NO RESTAURANTE.', 'Торкнися кнопки ЗАЙТИ ДО РЕСТОРАНУ.'))

fl('convite', 'aceito')
loc('restaurante', t('A mesa', 'Столик'), 'restaurante', V(
 (F('aceito'), t('A conta está paga e a vela, no fim. Lá fora, a noite está esperando.', 'Рахунок сплачено, свічка догоряє. Надворі чекає ніч.')),
 (F('convite'), t('YOU WALK? O convite está na mesa e ainda não tem resposta. A vela treme. A maritaca também.', 'YOU WALK? Запрошення лежить на столі, а відповіді ще немає. Свічка тремтить. Папуга теж.')),
 (None, t("""Mesa para dois. Ela não sabe onde pôr as pernas, ele não alcança o prato.
Ele não fala a língua dela, ela não fala a dele. Sobrou o inglês, que nenhum dos dois tem inteiro. Ele trouxe no bolso YOU e COLD. Ela trouxe WALK e YES. As palavras estão na mesa, entre a vela e os garfos.
Ela tem uma ideia para depois do jantar. Falta uma palavra, e a palavra está com ele.
(Toque em duas palavras para juntá-las.)""", """Столик на двох. Вона не знає, куди подіти ноги, він не дістає до тарілки.
Він не говорить її мовою, вона не говорить його. Лишилася англійська, якої жоден не має цілої. Він приніс у кишені YOU і COLD. Вона принесла WALK і YES. Слова лежать на столі, між свічкою та виделками.
У неї є думка, що робити після вечері. Бракує одного слова, і воно в нього.
(Торкнися двох слів, щоб їх з'єднати.)"""))), ['usar', 'olhar', 'dica'])
NAOC = NOT(F('convite'))
def word(id, w, desc): item(id, 'restaurante', t(w, w), desc, NOT(F('aceito')), tap='usar')
word('w-you', 'YOU', t('Palavra dele. Serve para apontar alguém. Ele tem usado bastante hoje.', 'Його слово. Ним показують на когось. Сьогодні він користується ним дуже часто.'))
word('w-cold', 'COLD', t('Palavra dele. A primeira que aprendeu na Irlanda, por necessidade.', 'Його слово. Перше, яке він вивчив в Ірландії, з необхідності.'))
word('w-walk', 'WALK', t('Palavra dela. Quem tem essas pernas gosta dessa palavra.', 'Її слово. Хто має такі ноги, той любить це слово.'))
word('w-yes', 'YES', t('Palavra dela. Pequena, e ela não a gasta à toa.', 'Її слово. Маленьке, і вона не розкидається ним.'))
item('vela', 'restaurante', t('vela', 'свічка'), t('Acesa pela garçonete, que está torcendo pelos dois de trás do balcão.', 'Її запалила офіціантка, яка з-за шинквасу вболіває за обох.'))
act('sair-noite', 'restaurante', t('Sair para a noite', 'Вийти в ніч'), F('aceito'))
rule('convida', 'usar', 'w-you', t("""A maritaca empurra YOU pela mesa, devagarinho, com a ponta do bico. A leleka encosta WALK do lado, ajeita e olha.
YOU WALK?
O convite é dela, com uma palavra dele. Ninguém respira. A garçonete enxuga o mesmo copo pela terceira vez.
Agora falta a resposta.""", """Папуга поволі, кінчиком дзьоба, підсуває їй через стіл своє YOU. Лелека ставить поруч WALK, поправляє й дивиться.
YOU WALK?
Запрошення її, а одне слово в ньому його. Ніхто не дихає. Офіціантка втретє витирає той самий келих.
Тепер бракує відповіді."""), [SET(convite=True)], NAOC, t('O convite já está feito. Repetir seria afobação. Falta responder.', 'Запрошення вже є. Повторювати не варто. Бракує відповіді.'), w='w-walk')
rule('responde', 'usar', 'w-yes', t("""A maritaca procura no bolso e só encontra COLD. É verdade, mas não é resposta. Então pega emprestado o YES dela, põe os dois lado a lado e empurra tudo de volta.
YES. COLD.
Sim, e está frio, e sim. A resposta é dele, com uma palavra dela, e foi a frase mais bonita que alguém disse em inglês naquela noite.""",
 """Папуга шукає в кишені й знаходить тільки COLD. Це правда, але не відповідь. Тоді він позичає в неї YES, кладе обидва слова поруч і посуває назад.
YES. COLD.
Так, і холодно, і так. Відповідь його, а одне слово в ній її, і гарнішої фрази того вечора англійською ніхто не сказав."""), [SET(aceito=True)], F('convite'), t('COLD, YES. Os dois concordam que está frio. Silêncio. O assunto acabou.', 'COLD, YES. Обоє погоджуються, що холодно. Тиша. Тему вичерпано.'), w='w-cold')
say('j-you-cold', 'usar', 'w-you', V((F('convite'), t('YOU COLD? Ela confirma que está. Ele continua devendo uma resposta.', 'YOU COLD? Вона підтверджує. А відповіді він так і не дав.')), (None, t('YOU COLD? A leleka verifica se está. Está.', 'YOU COLD? Лелека перевіряє, чи холодно їй. Холодно.'))), w='w-cold')
say('j-you-yes', 'usar', 'w-you', V((F('convite'), t('YES, YOU! Animador, mas ela perguntou uma coisa específica. E lá fora, como é que está mesmo?', 'YES, YOU! Приємно, але вона спитала про конкретне. А яка там, до речі, погода?')), (None, t('YES, YOU! Os dois apontam um para o outro, muito satisfeitos. Não quer dizer nada. Repetem.', 'YES, YOU! Обоє показують одне на одного, дуже задоволені. Це нічого не означає. Вони повторюють.'))), w='w-yes')
say('j-walk-yes', 'usar', 'w-walk', V((F('convite'), t('WALK, YES! É quase uma resposta, só que as duas palavras são dela. Ele precisa pôr alguma coisa do próprio bolso.', 'WALK, YES! Майже відповідь, але обидва слова її. Йому треба додати щось зі своєї кишені.')), (None, t('WALK, YES. Ela gosta de andar, isso ficou claro. Falta dizer com quem.', 'WALK, YES. Ходити вона любить, це ясно. Лишилося сказати, з ким.'))), w='w-yes')
say('j-walk-cold', 'usar', 'w-walk', V((F('convite'), t('WALK COLD. Isso é a previsão do tempo, e bastante exata. Mas ela queria um sim.', 'WALK COLD. Це прогноз погоди, і дуже точний. Але вона чекає на «так».')), (None, t('WALK COLD. Soa como o nome de uma banda triste.', 'WALK COLD. Звучить як назва сумного гурту.'))), w='w-cold')
# Palavra sozinha: regra que nunca vale, só com "else", para a tela esperar a segunda.
def so(id, tx): rule('so-' + id, 'usar', id, tx, when=F('festa'), els=tx)
so('w-you', t('YOU. Ele aponta para ela. Ela aponta para ele. Empate.', 'YOU. Він показує на неї. Вона показує на нього. Нічия.'))
so('w-cold', t('COLD. A vela concorda.', 'COLD. Свічка погоджується.'))
so('w-walk', t('WALK. A maritaca olha para as próprias pernas. Têm quatro centímetros.', 'WALK. Папуга дивиться на свої ноги. У них чотири сантиметри.'))
so('w-yes', t('YES. Entusiasmo geral, sem objeto definido.', 'YES. Загальне піднесення, невідомо чому.'))
rule('sai-noite', 'fazer', 'sair-noite', '', [{'goto': 'parque'}])
hint('h-convite', ALL(AT('restaurante'), NAOC), t('Ela quer propor uma coisa. Falta uma palavra que está com ele.', 'Вона хоче щось запропонувати. Бракує слова, яке в нього.'), t('Ela gosta de andar, e não quer ir sozinha.', 'Вона любить гуляти і не хоче йти сама.'), t('Junte YOU e WALK.', "З'єднай YOU і WALK."))
hint('h-resposta', ALL(AT('restaurante'), NOT(F('aceito'))), t('Uma palavra de cada um, outra vez.', 'Знову по одному слову від кожного.'), t('Que ele aceite, mas sem mentir sobre o clima.', 'Хай погодиться, але про погоду не бреше.'), t('Junte YES e COLD.', "З'єднай YES і COLD."))
hint('h-sair', AT('restaurante'), t('E a caminhada?', 'А прогулянка?'), t('A noite está lá fora.', 'Ніч надворі.'), t('Toque em SAIR PARA A NOITE.', 'Торкнися кнопки ВИЙТИ В НІЧ.'))

fl('voltas', v=0)
fl('portao-aberto')
TARDE = F('voltas', 4)
loc('parque', t('O parque', 'Парк'), [{'when': F('portao-aberto'), 'art': 'portao'}, {'when': ANY(F('voltas', 3), TARDE), 'art': 'parque-tarde'}, {'art': 'parque'}], V(
 (F('portao-aberto'), t('O portão está aberto. Nenhum dos dois tem pressa de passar por ele.', 'Брама відчинена. Ніхто з двох не поспішає виходити.')),
 (TARDE, t("""O portão está fechado. Eles andaram tanto que o parque foi dormir com os dois dentro.
A tranca fica do outro lado, lá no alto. A grade é estreita demais para uma cegonha e alta demais para uma maritaca.""", """Брама зачинена. Вони гуляли так довго, що парк ліг спати разом із ними.
Засув із того боку, високо вгорі. Ґрати завузькі для лелеки й зависокі для папуги.""")),
 (None, t("""Um parque pequeno, um caminho que dá a volta e um poste aceso. Está quase congelando. A respiração sai em flor.
Eles andam e conversam, naquele inglês manco, e o caminho, muito compreensivo, termina onde começa.""", """Маленький парк, доріжка по колу й один ліхтар. Майже мороз. Подих виходить квітами.
Вони йдуть і розмовляють тією ламаною англійською, а доріжка, дуже чуйна, закінчується там, де починається."""))), ALLV)
act('mais-volta', 'parque', t('Mais uma volta', 'Ще одне коло'), NOT(TARDE))
act('ir-casa', 'parque', t('Ir para casa', 'Іти додому'), NOT(TARDE))
item('poste', 'parque', t('poste', 'ліхтар'), t('O único aceso. Faz o que pode.', 'Єдиний, що світить. Старається, як може.'))
item('frio', 'parque', t('frio', 'холод'), t('Quase insuportável. Este “quase” é importante.', 'Майже нестерпний. Це «майже» важливе.'), NOT(TARDE))
item('portao', 'parque', t('portão', 'брама'), V((F('portao-aberto'), t('Aberto, com um arranhão novo no alto.', 'Відчинена, а вгорі нова подряпина.')), (None, t('De ferro, alto, fechado. Alguém passou a tranca sem olhar para trás.', 'Залізна, висока, зачинена. Хтось засунув засув і не озирнувся.'))), TARDE)
item('tranca', 'parque', t('tranca', 'засув'), t('Do lado de fora, no alto. Um bico curto e forte resolvia. Mas teria que estar lá em cima.', 'Із зовнішнього боку, вгорі. Короткий міцний дзьоб упорався б. Але ж він мусить бути аж там.'), ALL(TARDE, NOT(F('portao-aberto'))))
for n, tx in enumerate([
 t("""A primeira volta é para esquentar. Não esquenta. Ele conta de uma terra onde janeiro é verão e as mangas caem sozinhas. Ela acha que entendeu mal. Pede para repetir. Ele repete com as asas.
Ela pergunta por que alguém sairia de um lugar onde a fruta vem até você. Ele demora a responder, o que nele é raro, e explica com o caminho: aponta a curva, aponta a outra curva, aponta o ponto de onde tinham saído. Ela entende. Continuam andando em círculos, mas agora a dois, e fica diferente.""",
   """Перше коло, щоб зігрітися. Не гріє. Він розповідає про край, де січень улітку, а манго падають самі. Вона думає, що не так зрозуміла. Просить повторити. Він повторює крилами.
Вона питає, навіщо летіти звідти, де фрукти самі йдуть до тебе. Він відповідає не одразу, що з ним буває рідко, і пояснює доріжкою: показує один поворот, другий поворот, а тоді місце, звідки вони вийшли. Вона розуміє. Вони й далі ходять по колу, але тепер удвох, і це зовсім інше."""),
 t("""Na segunda volta é ela quem conta. De girassóis mais altos que gente, e de como se arruma um ninho para durar. Faltam palavras, e ela desenha com o bico na geada. Ele olha o desenho muito tempo. Não comenta, o que nele é um acontecimento.
No fim do desenho há um telhado, do outro lado de um campo. Ela não explica o telhado. Ele repara que ela olha para ele toda vez que o caminho vira para o leste.""",
   """На другому колі розповідає вона. Про соняшники, вищі за людей, і про те, як скласти гніздо, щоб стояло роками. Слів бракує, і вона малює дзьобом на інеї. Він довго дивиться на малюнок. І мовчить, а для нього це подія.
Скраю на малюнку є дах, по той бік поля. Про дах вона не пояснює. Він помічає, що вона обертається туди щоразу, як доріжка повертає на схід."""),
 t("""A terceira volta foi igual à segunda, só que mais devagar. A leleka podia jurar que não sentia mais os pés. A maritaca disse uma coisa em inglês que não existia em inglês. Fazia três graus, talvez menos. Nenhum dos dois mencionou a hora.
Ela abriu um pouco a asa, como quem não quer nada. Ele passou a andar do lado de dentro.""",
   """Третє коло було таке саме, як друге, тільки повільніше. Лелека могла заприсягтися, що не чує ніг. Папуга сказав щось англійською, чого в англійській немає. Було градусів зо три, а може, й менше. Ніхто з двох не згадав, котра година.
Вона трохи відвела крило, ніби між іншим. Він перейшов на той бік, де тепліше."""),
 t("""Na quarta volta as janelas em redor já estavam apagadas, e os dois continuavam falando. De quê, nenhum saberia dizer depois. De tudo. De sopa, de mar, de quem ronca. A certa altura ela riu, batendo o bico, e o som correu pelo parque inteiro como alguém aplaudindo.
Quando chegaram ao portão, ele estava trancado.""", """На четвертому колі вікна довкола вже погасли, а вони все говорили. Про що, потім не згадав би жоден. Про все. Про суп, про море, про те, хто хропе. У якусь мить вона засміялася, заклекотіла, і той звук пробіг цілим парком, наче хтось аплодував.
Коли дійшли до брами, вона була замкнена."""),
]):
    rule(f'volta-{n+1}', 'fazer', 'mais-volta', tx, [SET(voltas=n + 1)], F('voltas', n))
say('casa-nao', 'fazer', 'ir-casa', V(
 (F('voltas', 0), t('Ainda é cedo. Não é, mas ainda é.', 'Ще рано. Ні, не рано, але ще рано.')),
 (F('voltas', 1), t('Ela diz que o caminho de casa passa pelo outro lado do parque. Não passa.', 'Вона каже, що дорога додому йде через той бік парку. Не йде.')),
 (F('voltas', 2), t('Ele jura que esqueceu alguma coisa lá no banco. Os dois vão ver. Não era nada.', 'Він присягається, що щось забув на лавці. Вони йдуть дивитися. Там нічого немає.')),
 (None, t('Os dois param. Os dois dizem “então...”. Os dois recomeçam a andar.', 'Обоє зупиняються. Обоє кажуть: «Ну що ж...» І обоє йдуть далі.'))))
say('frio-m', 'maritaca', 'frio', t('A maritaca xinga o frio em português. O frio não fala português.', 'Папуга лає холод португальською. Холод португальської не знає.'))
say('frio-l', 'leleka', 'frio', t('A leleka diz que já viu frio pior. É verdade, e não ajuda.', 'Лелека каже, що бачила гірший холод. Це правда, і це не допомагає.'))
say('frio-j', 'juntos', 'frio', t('A dois, ele cai para “bastante”.', 'Удвох він меншає до «досить холодно».'))
TR = ['tranca', 'portao']
ABERTO = t('Já está aberto.', 'Уже відчинено.')
rule('portao-so-ele', 'maritaca', TR, t('A maritaca passa pela grade sem dificuldade e olha para cima. A tranca está a três cegonhas de altura. Ele pula. Pula de novo. Volta para dentro, porque lá fora não tinha com quem conversar.', 'Папуга легко пролазить крізь ґрати й дивиться вгору. Засув десь на висоті трьох лелек. Він підстрибує. Ще раз. І вертається всередину, бо надворі нема з ким говорити.'), when=NOT(F('portao-aberto')), els=ABERTO)
rule('portao-so-ela', 'leleka', TR, t('A leleka estica o pescoço até o alto e enfia o bico na grade. Quase alcança. O bico escorrega, fino demais, e ela fica presa um instante. Faz de conta que era alongamento.', 'Лелека витягує шию догори й просовує дзьоб крізь ґрати. Майже дістає. Дзьоб ковзає, надто тонкий, і на мить застрягає. Вона вдає, що просто розминалася.'), when=NOT(F('portao-aberto')), els=ABERTO)
rule('portao-abre', 'juntos', TR, t("""A leleka abaixa a cabeça. A maritaca olha para a cabeça, olha para ela, pede licença em três línguas e sobe. Ela se levanta inteira, com ele em cima.
Lá do alto, ele se pendura de cabeça para baixo, passa meio corpo pela grade e morde a tranca. Clac.
É a primeira coisa que os dois fazem juntos. Ficou meio ridículo. Os dois acham que ficou ótimo.""", """Лелека нахиляє голову. Папуга дивиться на голову, дивиться на неї, просить дозволу трьома мовами й залазить. Вона випростується на весь зріст, а він зверху.
Там він повисає вниз головою, протискається до половини крізь ґрати й кусає засув. Клац.
Це перше, що вони зробили разом. Вийшло трохи смішно. Обоє вважають, що вийшло чудово."""), [SET(portao_aberto=True)], NOT(F('portao-aberto')), ABERTO)
act('pagina-3', 'parque', t('Virar a página', 'Перегорнути сторінку'), F('portao-aberto'))
rule('p3', 'fazer', 'pagina-3', '', [{'goto': 'hostel'}])
hint('h-volta', ALL(AT('parque'), NOT(TARDE)), t('Isto não é um problema. Não procure solução.', "Це не задача. Не шукай розв'язку."), t('Ninguém quer ir para casa.', 'Додому ніхто не хоче.'), t('Toque em MAIS UMA VOLTA. Quantas vezes? Até eles cansarem, e eles não cansam.', 'Торкнися кнопки ЩЕ ОДНЕ КОЛО. Скільки разів? Поки не втомляться, а вони не втомлюються.'))
hint('h-portao', ALL(AT('parque'), NOT(F('portao-aberto'))), t('Ele cabe e não alcança. Ela alcança e não cabe.', 'Він пролазить, але не дістає. Вона дістає, але не пролазить.'), t('Um em cima do outro, talvez.', 'Може, хай один стане на іншого.'), t('Toque em OS DOIS e depois em tranca.', 'Торкнися кнопки РАЗОМ, а потім слова «засув».'))
hint('h-p3', AT('parque'), t('Está aberto.', 'Відчинено.'), t('A noite acabou, a história não.', 'Ніч скінчилася, історія ні.'), t('Vire a página.', 'Перегорни сторінку.'))

# =============================================== IV. aprendendo a cantar juntos
fl('ele-mudo', 'aprovado')
loc('hostel', t('A porta do hostel', 'Двері гостелу'), 'hostel', V(
 (F('aprovado'), t('A fileira abriu caminho. Alguém lá no fundo ainda está batendo o bico, baixinho, fazendo comentários.', 'Шеренга розступилася. Десь позаду хтось іще тихенько клекоче, коментує.')),
 (None, t("""Segundo encontro. Ela mora num hostel, com outras lelekas. A maritaca vem buscá-la com uma flor na pata, toca a campainha, e a porta se abre.
São muitas. Todas altas. Todas inclinam o pescoço no mesmo ângulo e o examinam de cima a baixo, o que é rápido, porque ele é curto.""", """Друге побачення. Вона живе в гостелі разом з іншими лелеками. Папуга приходить по неї з квіткою в лапі, дзвонить, і двері відчиняються.
Їх багато. Усі високі. Усі схиляють шиї під тим самим кутом і оглядають його згори донизу. Це недовго, бо він короткий."""))), ALLV)
item('lelekas', 'hostel', t('as outras lelekas', 'інші лелеки'), V((F('aprovado'), t('Uma delas pisca para ele. Ou é cisco.', 'Одна йому підморгує. Або смітинка в оці.')), (None, t('Uma fileira de bicos compridos. Não são más. Só já viram muita coisa, e cuidam umas das outras.', 'Ряд довгих дзьобів. Вони не злі. Просто багато бачили й бережуть одна одну.'))))
item('flor', 'hostel', t('flor', 'квітка'), t('Uma flor, em janeiro. Não pergunte.', 'Квітка. У січні. Краще не питати.'))
rule('hostel-ele', 'maritaca', 'lelekas', t('A maritaca abre o bico para se apresentar. Nada. Ele, que nunca ficou sem assunto na vida, fica. Levanta a flor um pouco mais.', 'Папуга роззявляє дзьоба, щоб відрекомендуватися. Нічого. Він ніколи в житті не лишався без слів, а тут лишився. Піднімає квітку трохи вище.'), [SET(ele_mudo=True)], NOT(F('aprovado')), t('Ele já passou. Melhor não reabrir o processo.', 'Його вже схвалили. Краще не переглядати справу.'))
say('hostel-flor', ['maritaca', 'juntos'], 'flor', t('A flor treme. Pode ser o vento.', 'Квітка тремтить. Може, то вітер.'))
say('hostel-flor-l', 'leleka', 'flor', t('Ela aceita a flor com a ponta do bico, com um cuidado enorme, e a devolve para ele segurar. A flor é dela, mas quem carrega é ele.', 'Вона бере квітку кінчиком дзьоба, дуже обережно, і віддає йому потримати. Квітка її, а несе він.'))
rule('hostel-ela', 'leleka', 'lelekas', V((F('ele-mudo'), t('Ela chega por trás da fileira e bate o bico três vezes, curto. As outras se entreolham, olham de novo para ele, para a flor, para o tamanho dele, e abrem caminho. Ele não sabe o que ela disse. Nunca vai saber.', 'Вона підходить іззаду й тричі коротко клацає дзьобом. Інші перезираються, ще раз дивляться на нього, на квітку, на його зріст і розступаються. Він не знає, що вона сказала. І ніколи не дізнається.')),
 (None, t('Ela bate o bico três vezes, curto, antes que ele tente explicar alguma coisa. As outras se entreolham, olham de novo para ele, para a flor, e abrem caminho. Ele não sabe o que ela disse. Nunca vai saber.', 'Вона тричі коротко клацає дзьобом, поки він не почав пояснювати. Інші перезираються, ще раз дивляться на нього, на квітку і розступаються. Він не знає, що вона сказала. І ніколи не дізнається.'))), [SET(aprovado=True)], NOT(F('aprovado')), t('Já está resolvido.', 'Уже все вирішено.'))
say('hostel-dois', 'juntos', 'lelekas', t('Juntos ainda não. Primeiro alguém precisa falar por ele.', 'Разом іще зарано. Спершу хтось має замовити за нього слово.'), NOT(F('aprovado')))
act('cozinhar', 'hostel', t('Ir para a cozinha dele', 'Іти до нього на кухню'), F('aprovado'))
rule('p4', 'fazer', 'cozinhar', '', [{'goto': 'cozinha'}])
hint('h-hostel', ALL(AT('hostel'), NOT(F('aprovado'))), t('Ele não vai se salvar sozinho.', 'Сам він не врятується.'), t('Quem fala a língua delas?', 'А хто говорить їхньою мовою?'), t('Toque em LELEKA e depois em as outras lelekas.', 'Торкнися кнопки ЛЕЛЕКА, а потім слів «інші лелеки».'))
hint('h-p4', AT('hostel'), t('O fogão está esperando.', 'Плита чекає.'), t('Ele prometeu cozinhar.', 'Він обіцяв готувати.'), t('Toque em IR PARA A COZINHA DELE.', 'Торкнися кнопки ІТИ ДО НЬОГО НА КУХНЮ.'))

fl('cortou', 'pao-no-forno', 'mexeu', 'jantou', 'ruim-dito', 'ruim-entendido', 'outro-dia', 'roubou', 'poc-entendido', 'pediu', 'no-aberto', 'respondeu')
D2 = F('outro-dia')
D1 = NOT(D2)
P1 = ALL(D2, F('roubou'), NOT(F('poc-entendido')))
K = AT('cozinha')
loc('cozinha', t('A cozinha', 'Кухня'), [{'when': D2, 'art': 'cozinha-dela'}, {'art': 'cozinha'}], V(
 (F('respondeu'), t('A cozinha cheira a manteiga e a trigo-sarraceno. No teto há um alçapão, e por ele se vê a noite.', 'На кухні пахне маслом і гречкою. У стелі є люк, а крізь нього видно ніч.')),
 (F('no-aberto'), t('As sementes estão na mesa, numa fileira. Ele está olhando para ela, de peito estufado, esperando.', 'Насінини лежать на столі рядочком. Він дивиться на неї, випнувши груди, і чекає.')),
 (F('poc-entendido'), t('Paz na cozinha. A colher de pau voltou para a panela. A trouxinha está na ponta da mesa, onde ela sempre a deixa, com o nó de sempre.', "На кухні мир. Дерев'яна ложка повернулася в каструлю. Клуночок лежить на краю столу, де вона його завжди кладе, з тим самим вузлом.")),
 (P1, t('A colher de pau está no ar. Um pelmeni está no ar. Uma palavra também.', "Дерев'яна ложка в повітрі. Пельмень у повітрі. І одне слово теж.")),
 (D2, t("""Outro dia, a mesma cozinha, só que agora quem manda no fogão é ela. Gretchka na panela, tchebureki na frigideira e, na tábua, pelmeni em fila, contados.
Ele foi avisado de que é visita. Está sentado. Sentado do lado dos pelmeni.""", """Інший день, та сама кухня, але тепер біля плити господиня вона. Гречка в каструлі, чебуреки на сковорідці, а на дошці рядами пельмені, пораховані.
Йому сказали, що він гість. Він сидить. Сидить якраз біля пельменів.""")),
 (F('ruim-entendido'), t('A chuva continua ruim, agora em duas línguas. Na mesa há um caderninho novo.', 'Дощ такий самий поганий, тепер уже двома мовами. На столі лежить новий записник.')),
 (F('ruim-dito'), t('Ela está sentada, muito reta, olhando para a parede. Ele está de pé, muito sorridente, sem saber de nada.', 'Вона сидить дуже рівно й дивиться в стіну. Він стоїть, усміхається на весь дзьоб і ні про що не здогадується.')),
 (F('jantou'), t('Pratos vazios, os dois. Lá fora, a chuva da Irlanda cai deitada. Na parede, o relógio sem ponteiros continua dando a hora que quer.', 'Обидві тарілки порожні. Надворі ірландський дощ падає лежачи. На стіні годинник без стрілок показує, що сам захоче.')),
 (None, t("""A cozinha dele. Hoje a maritaca vai fazer strogonoff, um prato que ela já conhecia, com outro passaporte. Os ingredientes estão na tábua, a panela é funda, a massa do pão de queijo espera pelo forno.
Na parede há um relógio sem ponteiros. Já estava assim quando ele chegou.""", """Його кухня. Сьогодні папуга готує бефстроганов. Цю страву вона знала й раніше, тільки з іншим паспортом. Продукти на дошці, каструля глибока, а тісто на сирні булочки, «пау-ді-кейжу», чекає на духовку.
На стіні годинник без стрілок. Таким він тут і був."""))), [{'when': P1, 'verbs': ['olhar', 'maritaca', 'leleka', 'juntos', 'usar', 'dica']}, {'verbs': ALLV}])
item('ingredientes', 'cozinha', t('ingredientes', 'продукти'), V((F('cortou'), t('Cortados e na panela.', 'Порізані й уже в каструлі.')), (None, t('Tudo inteiro, ainda. Alguém com bico curto e forte precisa tomar uma atitude.', 'Поки що все ціле. Потрібен хтось із коротким міцним дзьобом і рішучим характером.'))), ALL(D1, NOT(F('jantou'))))
item('panela', 'cozinha', t('panela', 'каструля'), V((D2, t('Gretchka. Solta, cheirosa, do jeito dela.', 'Гречка. Розсипчаста, запашна, як у неї вміється.')), (F('jantou'), t('Raspada.', 'Вишкрябана.')), (F('mexeu'), t('Cremoso, no ponto. Os dois fazem de conta que não estão impressionados.', 'Ніжний, якраз готовий. Обоє вдають, що їх це не вразило.')), (None, t('Funda como um poço. O que pega no fundo queima.', 'Глибока, як криниця. Що пристане до дна, те й пригорить.'))))
item('forno', 'cozinha', t('forno', 'духовка'), V((F('jantou'), t('Apagado. Sobrou um pão de queijo. Não vai sobrar por muito tempo.', 'Вимкнена. Лишилася одна булочка. Це ненадовго.')), (F('pao-no-forno'), t('Os pães de queijo incham devagar. É o único relógio da casa que funciona.', 'Сирні булочки поволі ростуть. Це єдиний справний годинник у хаті.')), (None, t('Quente e vazio. A massa está do lado.', 'Гаряча й порожня. Тісто поруч.'))), D1)
item('mesa', 'cozinha', t('mesa', 'стіл'), t('Dois pratos. Um deles em cima de uma pilha de livros, para ele alcançar.', 'Дві тарілки. Одна стоїть на стосі книжок, щоб він діставав.'), ALL(D1, NOT(F('jantou'))))
item('janela', 'cozinha', t('janela', 'вікно'), t('Chuva deitada, morro cinza, um pássaro irlandês com cara de quem escolheu isso.', 'Лежачий дощ, сіра гора і якийсь ірландський птах із таким виглядом, наче сам це обрав.'), D1)
item('relogio', 'cozinha', t('relógio', 'годинник'), t('Sem ponteiros. Ninguém consegue consertar, e ninguém conserta. Está sempre certo, à maneira dele.', 'Без стрілок. Ніхто не може його полагодити, і ніхто не лагодить. По-своєму він завжди правий.'))
item('pelmeni', 'cozinha', t('pelmeni', 'пельмені'), V((F('roubou'), t('Há um buraco na terceira fila.', 'У третьому ряду дірка.')), (None, t('Redondinhos, enfarinhados, em filas de sete. Ela contou. Ele não sabe que ela contou.', 'Кругленькі, в борошні, рядами по сім. Вона порахувала. Він не знає, що вона порахувала.'))), D2)
item('tchebureki', 'cozinha', t('tchebureki', 'чебуреки'), t('Meias-luas douradas, estalando na frigideira. Quentes demais para roubar. Ele já verificou.', 'Золоті півмісяці шкварчать на сковорідці. Загарячі, щоб красти. Він перевірив.'), D2)
say('relogio-x', ['maritaca', 'leleka', 'juntos'], 'relogio', t('Tentam. Discutem. Decidem que a hora é essa mesmo.', 'Пробують. Сперечаються. Вирішують, що зараз саме стільки.'))
rule('corta', 'maritaca', 'ingredientes', t('Crac, crac, crac. A maritaca corta tudo num minuto, metade em cubos e metade em entusiasmo, e joga na panela. O molho começa a borbulhar lá no fundo, onde ele não enxerga.', 'Хрусь, хрусь, хрусь. За хвилину папуга все порізав, половину кубиками, половину як вийшло, і вкинув у каструлю. Соус забулькав десь на дні, куди йому не видно.'), [SET(cortou=True)], NOT(F('cortou')), t('Já está tudo na panela.', 'Усе вже в каструлі.'))
say('corta-l', ['leleka', 'juntos'], 'ingredientes', t('Ela pega um cogumelo com a ponta do bico, muito delicada, e olha para o resto. Desse jeito, jantam na quinta-feira.', 'Вона бере кінчиком дзьоба один гриб, дуже делікатно, і дивиться на решту. Так вечеря буде в четвер.'), NOT(F('cortou')))
rule('mexe', 'leleka', 'panela', t('A leleka segura a colher no bico, desce o pescoço panela adentro e mexe lá no fundo, em círculos lentos. O cheiro muda de ideia e fica maravilhoso. Ela não diz que na terra dela se faz de outro jeito. Só pensa alto, com as sobrancelhas.', 'Лелека бере ложку в дзьоб, опускає шию в каструлю й поволі мішає на самому дні. Запах передумує і стає чудовим. Вона не каже, що в них це готують інакше. Тільки думає про це, дуже помітно.'), [SET(mexeu=True)], ALL(D1, F('cortou'), NOT(F('mexeu'))))
say('mexe-nada', 'leleka', 'panela', V((D2, t('Ela mexe a gretchka uma vez, sem olhar. Está perfeita.', 'Вона раз помішує гречку, не дивлячись. Ідеально.')), (F('jantou'), t('Não sobrou nada para mexer.', 'Мішати вже нічого.')), (F('mexeu'), t('Está no ponto. Mexer mais é vaidade.', 'Уже готово. Далі мішати то гординя.')), (None, t('A panela ainda está vazia. Falta cortar tudo.', 'Каструля ще порожня. Треба все нарізати.'))))
say('mexe-m', 'maritaca', 'panela', V((D2, t('Ele levanta a tampa. Ela abaixa a tampa. Ninguém diz nada.', 'Він піднімає кришку. Вона опускає кришку. Ніхто нічого не каже.')), (F('jantou'), t('Ele entra na panela para conferir. Sai limpo, e ela também.', 'Він залазить у каструлю перевірити. Виходить чистий, і каструля теж.')), (F('mexeu'), t('Ele prova. Fecha os olhos. Prova de novo, por rigor científico.', 'Він куштує. Заплющує очі. Куштує ще раз, для наукової точності.')), (None, t('Ele se debruça na borda para alcançar o fundo, escorrega e é resgatado pelo rabo. O bico é forte, mas é curto.', 'Він перехиляється через край, щоб дістати до дна, зісковзує, і його витягують за хвіст. Дзьоб міцний, але короткий.'))))
rule('assa', 'maritaca', 'forno', t('Ele enrola as bolinhas, conta, enfileira e fecha o forno. Os pães de queijo começam a crescer. Quando crescerem, está na hora, e isso dispensa relógio.', 'Він качає кульки, рахує, викладає рядочком і зачиняє духовку. Булочки починають рости. Виростуть, отже, час, і годинника не треба.'), [SET(pao_no_forno=True)], NOT(F('pao-no-forno')), t('Já foram. Abrir o forno agora não ajuda ninguém.', 'Уже зроблено. Відчиняти духовку тепер не варто.'))
say('assa-l', ['leleka', 'juntos'], 'forno', t('Ela aproxima o bico da massa, desconfiada. Queijo dentro do pão? Deixa isso com ele.', 'Вона нахиляється до тіста з підозрою. Сир усередині булки? Хай цим займається він.'), NOT(F('pao-no-forno')))
rule('janta', 'juntos', 'mesa', t("""Jantam. O strogonoff ficou ótimo. O pão de queijo ficou ótimo. Ela come o primeiro devagar, por educação, o segundo por curiosidade e o quarto sem explicação.
Lá fora continua chovendo. Os dois olham para a janela, felizes, e ficam sem assunto por um instante.""", """Вечеряють. Бефстроганов вийшов чудовий. Булочки вийшли чудові. Першу вона їсть поволі, з чемності, другу з цікавості, а четверту вже без пояснень.
Надворі далі дощить. Обоє дивляться у вікно, щасливі, і на мить не знають, що сказати."""), [SET(jantou=True)], ALL(F('mexeu'), F('pao-no-forno')), V((NOT(F('cortou')), t('Mesa posta, panela vazia. Primeiro é preciso cozinhar.', 'Стіл накрито, каструля порожня. Спершу треба приготувати.')), (NOT(F('mexeu')), t('O molho está pegando no fundo da panela. Alguém precisa alcançar lá embaixo.', 'Соус пристає до дна. Хтось має туди дістати.')), (None, t('Falta o pão de queijo. Sem ele, a maritaca se recusa a chamar isto de jantar.', 'Бракує сирних булочок. Без них папуга відмовляється називати це вечерею.'))))
say('janta-um', ['maritaca', 'leleka'], 'mesa', t('Jantar é coisa para os dois.', 'Вечеряти треба вдвох.'))
# --- “ruim”: em português lê-se o que ele disse; em ucraniano, o borrão que ela ouviu.
rule('ruim-diz', 'maritaca', 'janela', t("""A maritaca vai até a janela, olha aquela chuva deitada e resume a situação, alto, com gosto:
— RUIM!
A leleka larga o garfo. Ouviu outra coisa. Em russo, aquilo é o tipo de palavra que não se diz num segundo encontro, e muito menos com esse sorriso.""", """Папуга підходить до вікна, дивиться на той лежачий дощ і голосно, зі смаком, підбиває підсумок:
— ▒▒▒▒!
Лелека впускає виделку. Це слово вона знає, з російської. Такого на другому побаченні не кажуть, та ще й з такою усмішкою."""), [SET(ruim_dito=True)], ALL(F('jantou'), NOT(F('ruim-dito')), D1))
say('ruim-repete', 'maritaca', 'janela', V((NOT(F('jantou')), t('Agora não. As patas estão com farinha, e a panela, no fogo.', 'Не зараз. Лапи в борошні, каструля на вогні.')), (F('ruim-entendido'), t('— Pohano! — grita ele para a chuva, exibindo-se.', '— Погано! — кричить він дощеві, хизуючись.')), (None, t('— RUIM! RUIM! — explica a maritaca, mais alto, para ajudar. Não ajuda. Ela já está olhando para a porta.', '— ▒▒▒▒! ▒▒▒▒! — пояснює папуга ще голосніше, щоб допомогти. Не допомагає. Вона вже поглядає на двері.'))))
say('ruim-l', 'leleka', 'janela', V((ALL(F('ruim-dito'), NOT(F('ruim-entendido'))), t('Sozinha ela não vai até a janela. Está ofendida, sentada, muito reta. Alguém precisa levá-la até lá.', 'Сама вона до вікна не піде. Сидить ображена, дуже рівно. Хтось має її туди підвести.')), (None, t('Chove. Ela já viu coisa pior e já viu coisa melhor.', 'Дощить. Вона бачила й гірше, бачила й краще.'))))
rule('ruim-aprende', 'juntos', 'janela', t("""Ele a leva pela ponta da asa até a janela e aponta. A chuva. O morro. O pássaro encharcado.
— Ruim — diz, baixinho desta vez, e faz uma careta.
Ela olha a chuva. Olha a careta. E entende, e bate o bico de tanto rir.
— Pohano — ensina ela, apontando para a mesma chuva.
— Pohano — repete ele, que repete tudo.
Ela pega um caderninho e anota a primeira linha. Vai ser útil.""", """Він бере її за кінчик крила, веде до вікна й показує. Дощ. Гора. Змоклий птах.
— Ruim, — каже тепер тихенько і кривиться.
Вона дивиться на дощ. Дивиться на його гримасу. І розуміє, і клекоче від сміху. Це ж просто про погоду!
— Погано, — вчить вона й показує на той самий дощ.
— Погано, — повторює він, бо він повторює все.
Вона бере записник і пише перший рядок. Знадобиться."""), [SET(ruim_entendido=True), {'move': {'dicionario': INV}}], ALL(F('ruim-dito'), NOT(F('ruim-entendido'))))
say('ruim-j', 'juntos', 'janela', t('Olham a chuva juntos. É melhor assim.', 'Дивляться на дощ удвох. Так краще.'))
VERB = [('RUIM: o contrário de bom. Não é o que ela ouviu.', 'RUIM (руїн): те саме, що «погано». Не те, що їй почулося.'),
        ('POCARAIO: “eu vou castigar”. Não é o que ele ouviu.', 'ПОКАРАЮ: саме це й сказано. Не те, що йому почулося.'),
        ('PITASHKA: ela.', 'ПІТАШКА: я.'),
        ('OPA, BÃO?: abre qualquer porta no Brasil.', 'OPA, BÃO? (опа, бау?): відчиняє будь-які двері в Бразилії.')]
dic = lambda n: t('Um caderninho com a letra dela.\n' + '\n'.join(e[0] for e in VERB[:n]), 'Записник, її почерк.\n' + '\n'.join(e[1] for e in VERB[:n]))
fl('opa-aprendido')
item('dicionario', NONE, t('dicionário do ninho', 'словник гнізда'), V((F('opa-aprendido'), dic(4)), (F('respondeu'), dic(3)), (F('poc-entendido'), dic(2)), (None, dic(1))), NOT(ANY(AT('creditos'), AT('montanha'))))
act('dia-seguinte', 'cozinha', t('Virar a página', 'Перегорнути сторінку'), ALL(F('ruim-entendido'), D1))
rule('p5', 'fazer', 'dia-seguinte', '', [SET(outro_dia=True), {'goto': 'cozinha'}])
# --- “pocaraio”: o espelho. Em português, o que ele ouviu; em ucraniano, o que ela disse.
item('p-ruim', 'cozinha', t('“ruim”', '«ruim»'), t('A primeira palavra do dicionário. Parecia palavrão e era só a chuva.', 'Перше слово у словнику. Здавалося лайкою, а то був просто дощ.'), P1, tap='usar')
item('p-poc', 'cozinha', t('“pocaraio”', '«покараю»'), t('Ele ouviu direitinho. Ouviu, e não acredita que saiu daquele bico tão fino.', 'Звичайне слово. А він дивиться так, ніби вона вилаялася на всю вулицю.'), P1, tap='usar')
rule('rouba', 'maritaca', 'pelmeni', t("""A maritaca estica a pata, como quem se espreguiça, e um pelmeni some da terceira fila.
— Pocaraio! — diz a leleka, com a colher no ar.
A maritaca parou com o pelmeni no meio do caminho. Aquilo tinha saído daquele bico. Daquele bico tão fino. No Brasil, por bem menos que isso, mãe lava boca de filho com sabão.
Ele está chocado. Chocado como ela ficou com o “ruim”, e olhe que aquilo foi sério.""", """Папуга потягується, ніби просто так, і один пельмень зникає з третього ряду.
— Покараю! — каже лелека й піднімає ложку.
Папуга завмирає з пельменем на півдорозі. Очі круглі, дзьоб роззявлений. Можна подумати, вона сказала щось жахливе.
А він почув своєю мовою таке, за що в Бразилії мами миють дітям рота з милом. І від кого! Від такої вихованої лелеки.
Він приголомшений. Майже як вона тоді, біля вікна."""), [SET(roubou=True)], NOT(F('roubou')), V((F('poc-entendido'), t('Agora ele pede. Ela dá dois.', 'Тепер він просить. Вона дає два.')), (None, t('Ele nem se mexe. Ainda está ouvindo o eco.', 'Він і не ворухнеться. Досі чує луну.'))))
say('pelmeni-l', 'leleka', 'pelmeni', V((P1, t('Ela conta a terceira fila e repete a palavra, para não restar dúvida. Ele tapa os ouvidos.', 'Вона рахує третій ряд і повторює слово, щоб не було сумнівів. Він затуляє вуха.')), (None, t('Ela fecha mais um, com três dobras iguais, sem olhar.', 'Вона ліпить іще один, три однакові защипи, не дивлячись.'))))
say('pelmeni-j', 'juntos', 'pelmeni', V((F('poc-entendido'), t('Ela ensina a dobra. O dele parece um chapéu. Ela o cozinha assim mesmo.', 'Вона вчить його защипувати. У нього виходить капелюх. Вона варить і його.')), (P1, t('Ninguém vai fechar pelmeni enquanto houver um mal-entendido na mesa.', 'Поки на столі непорозуміння, пельменів ніхто не ліпитиме.')), (None, t('Ela diz que não precisa de ajuda. Ele continua olhando para a terceira fila.', 'Вона каже, що допомога не потрібна. Він далі дивиться на третій ряд.'))))
say('tcheb', ['maritaca', 'leleka', 'juntos'], 'tchebureki', t('Queima o bico. Mais cinco minutos.', "Обпече дзьоба. Ще п'ять хвилин."))
rule('poc-aprende', 'usar', 'p-poc', t("""A maritaca respira. Lembra-se da chuva, do garfo caído, da cara dela. “Ruim” também parecia palavrão, e não era.
Então, em vez de se ofender, ele pergunta. Aponta para o próprio ouvido, repete a palavra baixinho, com vergonha, e faz cara de interrogação.
A leleka entende onde ele foi parar e quase derruba a panela de tanto bater o bico. Depois explica, com a colher de pau: pelmeni roubado, colher, asa atrás das costas. Eu vou castigar. Só isso.
Ele larga o pelmeni. Ela anota no caderninho. E o castigo é sentar e aprender a dobrar.""", """Папуга видихає. Згадує дощ, виделку на підлозі, її обличчя. «Ruim» теж здавалося лайкою, а не було.
Тож він не ображається, а питає. Показує собі на вухо, пошепки, червоніючи, повторює слово й робить питальне обличчя.
Лелека розуміє, що саме він почув, і клекоче так, що мало не перекидає каструлю. Тоді пояснює дерев'яною ложкою: крадений пельмень, ложка, крило за спину. Покараю. Та й усе.
Він кладе пельмень на місце. Вона записує в записник. А покарання таке: сідай і вчися ліпити."""), [SET(poc_entendido=True)], w='p-ruim')
for x in ('p-poc', 'p-ruim'):
    so(x, t('Sozinha, a palavra só assusta. Talvez ao lado de outra que já assustou.', 'Саме по собі слово тільки лякає. Може, поруч з іншим, яке теж колись налякало.'))
# --- o nó
rule('pede', 'leleka', 'trouxinha', t("""A leleka olha para a trouxinha. Olha para o bico dele, que abre coquinho, corta cebola e solta tranca de portão. Abre o próprio bico, fecha, arruma uma colher que já estava arrumada.
Ela atravessou metade do mundo sem pedir nada a ninguém.
Empurra a trouxinha pela mesa, até a frente dele, e não diz nada. É assim que ela pede.""", """Лелека дивиться на клуночок. Дивиться на його дзьоб, що лущить кокоси, ріже цибулю й відсуває засуви. Розтуляє свій, стуляє, поправляє ложку, яка й так лежала рівно.
Вона перелетіла пів світу й ні в кого нічого не попросила.
Вона посуває клуночок через стіл, аж до нього, і мовчить. Отак вона просить."""), [SET(pediu=True)], ALL(F('poc-entendido'), NOT(F('pediu'))))
say('pede-antes', 'leleka', 'trouxinha', V((F('pediu'), t('Está na frente dele. Ela olha para o outro lado, para não apressar.', 'Клуночок уже перед ним. Вона дивиться вбік, щоб не квапити.')), (None, t('Ela puxa a trouxinha um pouco mais para perto. Um dia, talvez.', 'Вона присуває клуночок ближче до себе. Може, колись.'))))
rule('desata', 'maritaca', 'trouxinha', t("""Um nó é um coquinho com paciência. A maritaca vira a cabeça para um lado, para o outro, acha a ponta e puxa. O fio vermelho cede, inteirinho.
Dentro do pano há sementes de girassol. São de casa. São, por infelicidade, a comida favorita da maritaca.
A maritaca olha para as sementes. As sementes olham para a maritaca. É o momento de maior caráter de toda a sua vida.
Ele não come nenhuma. Põe uma por uma em fila, na mesa, e conta em voz alta, para ela conferir. Depois endireita o corpo, todo seguro, e a chama pelo nome que passou a semana treinando:
— Pitashka.""", """Вузол це той самий кокосик, тільки терплячий. Папуга схиляє голову на один бік, на другий, знаходить кінчик і тягне. Червона нитка піддається, ціла-цілісінька.
У хустині насіння соняшника. З дому. На біду, це улюблена їжа папуги.
Папуга дивиться на насіння. Насіння дивиться на папугу. Це мить найбільшої твердості характеру за все його життя.
Він не з'їдає жодної насінини. Викладає їх по одній у рядочок на столі й лічить уголос, щоб вона перевірила. Тоді випростується, дуже певний себе, і кличе її іменем, яке вчив цілий тиждень:
— Піташка."""), [SET(no_aberto=True), {'move': {'trouxinha': NONE}}], F('pediu'), t('A trouxinha é dela. Ele não encosta sem ser convidado.', 'Клуночок її. Без запрошення він його не чіпає.'))
say('desata-j', 'juntos', 'trouxinha', t('Quatro patas num nó só apertam mais.', 'Чотири лапи затягнуть вузол іще дужче.'))
item('sementes', 'cozinha', t('sementes', 'насіння'), t('Onze. Ele contou, ela contou, e as contas bateram.', 'Одинадцять. Рахував він, рахувала вона, і числа зійшлися.'), F('no-aberto'))
say('sementes-m', 'maritaca', 'sementes', t('Não. Ele senta em cima das próprias patas.', 'Ні. Він сідає на власні лапи.'))
say('sementes-l', ['leleka', 'juntos'], 'sementes', t('Ela as embrulha de novo no pano e, desta vez, em lugar do nó, dá um laço. Laço, os dois sabem desfazer.', "Вона знову загортає їх у хустину й цього разу зав'язує не вузол, а бант. Бант уміють розв'язати обоє."))
act('responder', 'cozinha', t('Responder', 'Відгукнутися'), ALL(F('no-aberto'), NOT(F('respondeu'))))
rule('responde-nome', 'fazer', 'responder', t("""Ela fica um instante parada, com a cabeça de lado. Depois bate o bico, uma vez, bem de leve.
Acertei, pensa a maritaca, e estufa o peito ainda mais. De primeira, e sem sotaque nenhum.
Ela anota alguma coisa no caderninho e não mostra. Dali em diante, quando alguém dizia Pitashka, era ela.""", """Правильно було б «пташка». Він учив це слово цілий тиждень, і десь дорогою воно підібрало зайву літеру.
Вона почула. Помітила. Схилила голову набік і подумала, що можна й виправити.
А тоді клацнула дзьобом, один раз, тихенько. І відгукнулася.
Він досі певен, що вимовив бездоганно. Ніхто йому нічого не сказав. І ти не кажи.
Відтоді, коли хтось гукав «Піташка», це була вона."""), [SET(respondeu=True)])
act('subir', 'cozinha', t('Subir ao telhado', 'Вилізти на дах'), F('respondeu'))
rule('p6', 'fazer', 'subir', '', [{'goto': 'telhado'}])
hint('h-corta', ALL(K, NOT(F('cortou'))), t('Cozinha se começa pela tábua.', 'Готувати починають із дошки.'), t('Cortar é com o bico curto.', 'Різати треба коротким дзьобом.'), t('Toque em MARITACA e depois em ingredientes.', 'Торкнися кнопки ПАПУГА, а потім слова «продукти».'))
hint('h-mexe', ALL(K, NOT(F('mexeu'))), t('Tem coisa pegando no fundo.', 'Там щось пристає до дна.'), t('Quem alcança o fundo de uma panela dessas?', 'А хто дістане до дна такої каструлі?'), t('Toque em LELEKA e depois em panela.', 'Торкнися кнопки ЛЕЛЕКА, а потім слова «каструля».'))
hint('h-assa', ALL(K, NOT(F('pao-no-forno'))), t('Falta a parte brasileira do jantar.', 'Бракує бразильської частини вечері.'), t('A massa está esperando pelo forno.', 'Тісто чекає на духовку.'), t('Toque em MARITACA e depois em forno.', 'Торкнися кнопки ПАПУГА, а потім слова «духовка».'))
hint('h-janta', ALL(K, NOT(F('jantou'))), t('Está pronto.', 'Готово.'), t('Ninguém janta sozinho hoje.', 'Сьогодні ніхто не вечеряє сам.'), t('Toque em OS DOIS e depois em mesa.', 'Торкнися кнопки РАЗОМ, а потім слова «стіл».'))
hint('h-ruim', ALL(K, NOT(F('ruim-dito'))), t('Ele não aguenta ficar calado muito tempo.', 'Довго мовчати він не може.'), t('O tempo lá fora merece um comentário.', 'Погода надворі заслуговує на коментар.'), t('Toque em MARITACA e depois em janela.', 'Торкнися кнопки ПАПУГА, а потім слова «вікно».'))
hint('h-ruim2', ALL(K, NOT(F('ruim-entendido'))), t('Repetir mais alto nunca funcionou para ninguém.', 'Повторювати голосніше ще нікому не допомогло.'), t('Ela precisa ver do que ele está falando.', 'Вона має побачити, про що він.'), t('Toque em OS DOIS e depois em janela.', 'Торкнися кнопки РАЗОМ, а потім слова «вікно».'))
hint('h-p5', ALL(K, D1), t('Outro dia, outra panela.', 'Інший день, інша каструля.'), t('Agora é a vez de ela cozinhar.', 'Тепер готувати буде вона.'), t('Vire a página.', 'Перегорни сторінку.'))
hint('h-rouba', ALL(K, NOT(F('roubou'))), t('Ele está sentado perto demais dos pelmeni.', 'Він сидить заблизько до пельменів.'), t('Você sabe o que ele vai fazer. Deixe.', 'Ти знаєш, що він зробить. Дозволь йому.'), t('Toque em MARITACA e depois em pelmeni.', 'Торкнися кнопки ПАПУГА, а потім слова «пельмені».'))
hint('h-poc', ALL(K, NOT(F('poc-entendido'))), t('Já aconteceu uma coisa parecida, ao contrário.', 'Щось схоже вже було, тільки навпаки.'), t('A palavra nova parece com uma do dicionário: as duas soaram feio e não eram.', 'Нове слово схоже на те, що в словнику: обидва прозвучали негарно, а були безневинні.'), t('Junte “ruim” e “pocaraio”.', "З'єднай «ruim» і «покараю»."))
hint('h-pede', ALL(K, NOT(F('pediu'))), t('Há um nó antigo naquela mesa.', 'На тому столі лежить старий вузол.'), t('Ele não vai tocar no que é dela. Ela é que precisa oferecer.', 'Чужого він не торкнеться. Вона сама має попросити.'), t('Toque em LELEKA e depois em trouxinha.', 'Торкнися кнопки ЛЕЛЕКА, а потім слова «клуночок».'))
hint('h-desata', ALL(K, NOT(F('no-aberto'))), t('Ela pediu.', 'Вона попросила.'), t('Bico curto, nó apertado.', 'Короткий дзьоб, тугий вузол.'), t('Toque em MARITACA e depois em trouxinha.', 'Торкнися кнопки ПАПУГА, а потім слова «клуночок».'))
hint('h-resp', ALL(K, NOT(F('respondeu'))), t('Ele a chamou.', 'Він її покликав.'), t('Está esperando, de peito estufado.', 'І чекає, випнувши груди.'), t('Toque em RESPONDER.', 'Торкнися кнопки ВІДГУКНУТИСЯ.'))
hint('h-p6', K, t('A noite está bonita.', 'Гарна ніч.'), t('Lá de cima se ouve melhor.', 'Згори краще чути.'), t('Toque em SUBIR AO TELHADO.', 'Торкнися кнопки ВИЛІЗТИ НА ДАХ.'))

fl('batida', 'cantaram')
TEL = AT('telhado')
loc('telhado', t('O telhado', 'Дах'), 'telhado', V(
 (F('opa-aprendido'), t('A cidade dorme, ou finge. No telhado, dois pássaros fazem planos.', 'Місто спить або вдає, що спить. На даху двоє птахів будують плани.')),
 (F('cantaram'), t('O último acorde ainda está em algum lugar por cima das chaminés. Falta combinar a viagem.', 'Останній звук іще висить десь над димарями. Лишилося домовитися про дорогу.')),
 (F('batida'), t('Toc, toc-toc. Toc, toc-toc. A leleka marca o tempo e olha para ele, de lado, esperando.', 'Клац, клац-клац. Клац, клац-клац. Лелека відбиває ритм і скоса дивиться на нього, чекає.')),
 (None, t("""Lua cheia, telhas molhadas, a cidade inteira para ouvir. A maritaca quer mostrar uma música do Brasil, daquelas que todo mundo da idade dele sabe de cor.
Ele tem voz e nenhum ritmo. Ela tem ritmo e nenhuma voz.""", """Повня, мокра черепиця, і ціле місто слухає. Папуга хоче показати їй одну бразильську пісню, з тих, що їх усі його ровесники знають напам'ять.
У нього є голос і зовсім немає ритму. У неї є ритм і зовсім немає голосу."""))), ALLV)
item('musica', 'telhado', t('música', 'пісня'), t('É sobre o tempo. Ele diz que nem precisa explicar.', 'Вона про час. Він каже, що пояснювати не треба.'), NOT(F('cantaram')))
item('lua', 'telhado', t('lua', 'місяць'), t('Redonda e sem ponteiros, como o relógio da cozinha.', 'Круглий і без стрілок, як годинник на кухні.'))
item('chamines', 'telhado', t('chaminés', 'димарі'), t('Boas para apoiar o cotovelo, se alguém ali tivesse cotovelo.', 'На них зручно спертися ліктем, якби тут у когось був лікоть.'))
rule('bate', 'leleka', 'musica', t('A leleka joga a cabeça para trás e bate o bico. Toc, toc-toc. Toc, toc-toc. Firme como chuva em telhado. Ainda falta muito para ser música, mas uma música já teria onde pousar.', 'Лелека закидає голову й клекоче. Клац, клац-клац. Клац, клац-клац. Рівно, як дощ по даху. До пісні ще далеко, але пісні вже було б де сісти.'), [SET(batida=True)], NOT(F('batida')), t('Ela já está marcando o tempo. Falta quem cante.', 'Вона вже тримає ритм. Бракує того, хто співає.'))
rule('canta', 'maritaca', 'musica', t("""Ele escuta duas voltas. Na terceira, entra.
E entra no lugar certo, pela primeira vez na vida, porque alguém guardou o lugar. A voz dele sobe, o bico dela segura, e por cima dos telhados as duas coisas se trançam.
Lá embaixo, na cozinha, o relógio sem ponteiros continua sem ponteiros. Ninguém tem pressa.
Quando acaba, uma janela se abre e alguém aplaude. Ou reclama. Na Irlanda é difícil saber.""", """Він слухає два такти. На третьому вступає.
І вступає вчасно, вперше в житті, бо хтось притримав йому місце. Його голос піднімається, її дзьоб веде, і над дахами вони сплітаються в одне.
Унизу, на кухні, годинник без стрілок так і стоїть без стрілок. Ніхто не поспішає.
Коли пісня стихає, відчиняється вікно, і хтось аплодує. Або лається. В Ірландії одразу не зрозумієш."""), [SET(cantaram=True)], F('batida'), t('Ele abre o peito e canta. A letra vai na frente, a melodia vem atrás, e as duas não se falam. Falta alguém marcando o tempo.', 'Він випинає груди й співає. Слова біжать попереду, мелодія ззаду, і вони не розмовляють. Бракує того, хто триматиме ритм.'))
say('canta-j', 'juntos', 'musica', t('Os dois começam ao mesmo tempo, cada um de um lado, e se atropelam no meio. Alguém tem que dar o tempo primeiro.', 'Обоє починають водночас, кожен зі свого кінця, і стикаються посередині. Хтось має першим задати ритм.'))
act('combinar', 'telhado', t('Combinar a viagem', 'Домовитися про дорогу'), ALL(F('cantaram'), NOT(F('opa-aprendido'))))
rule('combina', 'fazer', 'combinar', t("""— Brasil — diz ele. — Outubro. Família. Todos.
Ela pergunta quantos. Ele abre as asas, o máximo que dá, e pede desculpas.
Então ela quer saber como se cumprimenta tanta gente. Ele pensa muito e resume a sabedoria de um povo inteiro em duas palavras:
— Opa, bão?
Ela treina a noite toda. Diz para a lua, para as chaminés, para um gato. Fica tão bom que ele se arrepia. Vai para o dicionário.""", """— Бразилія, — каже він. — Жовтень. Родина. Усі.
Вона питає, скільки їх. Він розводить крила, наскільки може, і вибачається.
Тоді вона хоче знати, як вітатися з такою юрбою. Він довго думає і вкладає мудрість цілого народу у два слова:
— Opa, bão?
Опа, бау? Вона тренується всю ніч. Каже це місяцеві, димарям, котові. Виходить так добре, що в нього мурашки під пір'ям. Записано у словник."""), [SET(opa_aprendido=True), {'move': {'p-opa': INV}}])
item('p-opa', NONE, t('“Opa, bão?”', '«Opa, bão?»'), t('Cumprimento brasileiro, tamanho único. Serve para gente, bicho e situação.', 'Бразильське вітання, один розмір на всіх. Годиться для людей, птахів і будь-яких обставин.'), ANY(TEL, AT('porteira')))
say('opa-telhado', ['leleka', 'juntos'], 'p-opa', t('— Opa, bão? — diz ela para a lua. A lua, lisonjeada, continua cheia.', '— Opa, bão? — каже вона місяцеві. Місяць, потішений, лишається повним.'), TEL)
say('opa-telhado-m', 'maritaca', 'p-opa', t('Ele diz, ela repete. O dela já está melhor.', 'Він каже, вона повторює. У неї вже виходить краще.'), TEL)
act('pagina-7', 'telhado', t('Virar a página', 'Перегорнути сторінку'), F('opa-aprendido'))
rule('p7', 'fazer', 'pagina-7', '', [{'goto': 'porteira'}])
hint('h-bate', ALL(TEL, NOT(F('batida'))), t('Música começa por quem sabe esperar.', 'Пісня починається з того, хто вміє чекати.'), t('Primeiro o tempo, depois a voz.', 'Спершу ритм, потім голос.'), t('Toque em LELEKA e depois em música.', 'Торкнися кнопки ЛЕЛЕКА, а потім слова «пісня».'))
hint('h-canta', ALL(TEL, NOT(F('cantaram'))), t('Ela já está segurando o lugar dele.', 'Вона вже тримає йому місце.'), t('Falta a voz.', 'Бракує голосу.'), t('Toque em MARITACA e depois em música.', 'Торкнися кнопки ПАПУГА, а потім слова «пісня».'))
hint('h-comb', ALL(TEL, NOT(F('opa-aprendido'))), t('Há uma viagem pela frente.', 'Попереду дорога.'), t('Eles ainda não combinaram nada.', 'Вони ще ні про що не домовилися.'), t('Toque em COMBINAR A VIAGEM.', 'Торкнися кнопки ДОМОВИТИСЯ ПРО ДОРОГУ.'))
hint('h-p7', TEL, t('O Brasil está esperando.', 'Бразилія чекає.'), t('Não há mais nada a fazer no telhado.', 'На даху більше робити нічого.'), t('Vire a página.', 'Перегорни сторінку.'))
