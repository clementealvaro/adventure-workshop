# CONTÉM SPOILERS. Gera adventures/mavka-preludio/adventure.json (fonte do texto da Mavka).
import json
HERE='@aqui'; INV='@inventario'; NONE='@nenhum'
def T(s): return ' '.join(s.split())
def W(s): return '— O salgueiro sussurra, de longe: ' + T(s)

meta={"id":"mavka-preludio","title":"MAVKA · O PRELÚDIO","version":"1.1.0","kind":"aventura","scale":"P","language":"pt-BR",
 "search":"Aventura de texto ilustrada como um livro de contos ucraniano do início do século XX: aquarela e nanquim em papel creme. Toca-se em verbos e palavras, ou escreve-se em português, para explorar uma floresta em fim de inverno. Parecida com os adventures clássicos, feita para quem nunca jogou um.","note":"CONTÉM SPOILERS. Aventura real: o Álvaro e a esposa não devem ler este arquivo."}

intro={"art":"mavka","text":T("""Debaixo da casca do velho salgueiro, à beira do lago, uma coisa verde acorda. Primeiro os dedos, depois os cabelos, depois os olhos. É Mavka, o espírito da floresta, que dorme o inverno inteiro dentro da árvore e só sai quando a primavera chama.
Só que ninguém chamou. O ar ainda corta, o lago continua branco, nenhum pássaro voltou. Mavka saiu sozinha, e a floresta está errada.""")+"\n\n"+T("""(Para jogar, toque num verbo, como OLHAR, PEGAR, USAR, FALAR ou DAR, e depois numa das palavras sublinhadas. Sem verbo, tocar numa palavra é olhar para ela. Se quiser, escreva o que fazer no campo lá embaixo. Ficou sem ideia? O botão DICA pede ajuda ao salgueiro.)""")}

flags={k:False for k in ["falou-salgueiro","pena-caiu","kuts-trocou","vody-acordado","rio-solto","zlydni-fora","potercha-brincaram",
 "lisovyk-acordado","forno-aceso","fio-amarrado","pere-ofereceu","cotovia-na-fenda"]}

L={}
L["salgueiro"]={"name":"O Salgueiro","nouns":["salgueiro","margem"],"art":"salgueiro",
 "description":[{"when":{"flag":"falou-salgueiro"},"text":T("""A margem sul do lago, onde o velho salgueiro curva os galhos sobre o gelo. Na casca, ainda dá para ver a forma do lugar onde você dormiu. Ao norte, a margem segue até o lago aberto.""")},
  {"text":T("""A margem sul do lago. O velho salgueiro, sua casa, curva os galhos sobre o gelo como quem procura alguma coisa que caiu. Na casca, a forma do lugar onde você dormiu ainda está morna. Os galhos rangem baixinho: parece que a árvore quer falar com você. Ao norte, a margem segue até o lago aberto.""")}],
 "exits":{"norte":{"to":"lago","aliases":["lago"]}}}
L["lago"]={"name":"O Lago","nouns":["lago"],"art":"lago",
 "description":[{"when":{"flag":"rio-solto"},"text":T("""O lago ainda está coberto de gelo, mas agora o gelo estala e geme, porque a leste o rio voltou a correr. Na margem, a bétula morta com o ninho vazio. A oeste, a floresta se adensa em volta de um carvalho enorme; ao sul fica o seu salgueiro. Ao norte, entre os galhos, começa uma trilha.""")},
  {"when":{"flag":"kuts-trocou"},"text":T("""O lago inteiro está preso num gelo cinzento, rachado em linhas compridas. Na margem, a bétula morta com o ninho de cegonha vazio. A leste, onde devia se ouvir um rio, só silêncio; a oeste, a floresta se adensa em volta de um carvalho enorme; ao sul fica o seu salgueiro. Ao norte, entre os galhos, começa uma trilha.""")},
  {"text":T("""O lago inteiro está preso num gelo cinzento, rachado em linhas compridas. Sentado no meio do gelo, um diabinho de chapéu de pele joga pinhas para cima. Na margem, uma bétula morta se inclina, e lá no alto dela há um ninho de cegonha, vazio. A leste, onde devia se ouvir um rio, só silêncio; a oeste, a floresta se adensa em volta de um carvalho enorme; ao sul fica o seu salgueiro. Ao norte, entre os galhos, começa uma trilha.""")}]
 ,"exits":{"sul":{"to":"salgueiro","aliases":["salgueiro"]},"leste":{"to":"rio","aliases":["rio","moinho"]},"oeste":{"to":"carvalho","aliases":["carvalho","floresta"]},
  "norte":{"to":"trilha","aliases":["trilha","caminho"],"when":{"flag":"lisovyk-acordado"},"hidden":False,
    "else":T("""Ao norte, os galhos das árvores estão trançados como uma cerca viva, duros de gelo. Esses caminhos só abrem para quem o guardião da floresta deixar passar, e o guardião não responde há muito tempo.""")}}}
L["rio"]={"name":"O Rio Preso","nouns":["rio","moinho"],"art":"rio",
 "description":[{"when":{"flag":"rio-solto"},"text":T("""O rio voltou a correr, escuro e apressado, levando placas de gelo como jangadas. A roda do moinho gira e range, contente. Na margem, o Vodyanyk fuma o seu cachimbo com ar de quem foi pago. A oeste fica o lago; ao sul, rio abaixo, uma choupana.""")},
  {"when":{"flag":"vody-acordado"},"text":T("""O rio continua preso no gelo, mas agora tem um buraco redondo no meio, e dentro dele, com água pela cintura e um cachimbo vazio na boca, está o Vodyanyk, emburrado. A roda do velho moinho tem barbas de gelo. A oeste fica o lago; ao sul, rio abaixo, uma choupana.""")},
  {"text":T("""O rio está parado. Não congelado como todo inverno: parado, como se tivesse esquecido para onde ia. A roda do velho moinho tem barbas de gelo. Debaixo da superfície transparente dá para ver um rosto enorme e barbudo, de olhos fechados. A oeste fica o lago; ao sul, rio abaixo, uma choupana.""")}],
 "exits":{"oeste":{"to":"lago","aliases":["lago"]},"sul":{"to":"choupana","aliases":["choupana","casa","cabana"]}}}
L["choupana"]={"name":"A Choupana","nouns":["choupana","casa","cabana"],
 "art":[{"when":{"not":{"flag":"zlydni-fora"}},"art":"zlydni"},{"art":"choupana"}],
 "description":[{"when":{"not":{"flag":"zlydni-fora"}},"text":T("""A choupana do velho moleiro, abandonada desde o outono. Lá dentro, uma bagunça de dar dó: cinza espalhada, panos rasgados, cestos virados, e no meio disso tudo uma dúzia de criaturinhas magras e cinzentas, rindo e revirando o pouco que sobrou. São os Zlydni, os espíritos da miséria. Quando uma casa fica sem dono, eles chegam. A saída fica ao norte, rio acima.""")},
  {"text":T("""A choupana do velho moleiro, varrida e em paz. Um forno grande de barro branco ocupa metade da parede; numa prateleira ficaram as coisas que o moleiro esqueceu. A janelinha tem geada por dentro. A saída fica ao norte, rio acima.""")}],
 "exits":{"norte":{"to":"rio","aliases":["rio","moinho","fora"]},"fora":{"to":"rio"}}}
L["carvalho"]={"name":"O Carvalho do Lisovyk","nouns":["carvalho"],"art":"carvalho",
 "description":[{"when":{"flag":"lisovyk-acordado"},"text":T("""O coração da floresta. O carvalho velho parece respirar de novo, e o Lisovyk está encostado nele, apoiado no cajado. A leste fica o lago; ao sul, o chão afunda num pântano.""")},
  {"text":T("""O coração da floresta. Um carvalho tão velho que ninguém lembra de quando era pequeno, com um oco escuro na base, alto como uma porta. É a casa do Lisovyk, o guardião da floresta. Você chama, e só o eco responde. A leste fica o lago; ao sul, o chão afunda num pântano.""")}],
 "exits":{"leste":{"to":"lago","aliases":["lago"]},"sul":{"to":"pantano","aliases":["pantano","brejo"]}}}
L["pantano"]={"name":"O Pântano","nouns":["pantano","brejo"],"art":"pantano",
 "description":T("""Névoa baixa, água preta entre tufos de capim seco, uma passarela de tábuas podres. Luzinhas pálidas pulam de um tufo a outro, e quando você olha direto para elas, viram risadas. São os Potercha, as crianças do pântano. Ao norte fica o carvalho.""")
 ,"exits":{"norte":{"to":"carvalho","aliases":["carvalho"]}}}
L["trilha"]={"name":"A Trilha","nouns":["trilha","bifurcacao"],"art":"trilha",
 "description":T("""A trilha sobe entre pinheiros escuros e bétulas nuas. Lá no alto, contra o céu, aparece uma rocha negra. Num desvio à esquerda, faíscas alaranjadas dançam no meio do mato, e entre elas está um rapaz de cabelo de fogo, sorrindo como quem conhece você. Ao sul, a trilha desce para o lago.""")
 ,"exits":{"sul":{"to":"lago","aliases":["lago"]},
  "norte":{"to":"rocha","aliases":["rocha","pedra","subida"],"when":{"flag":"fio-amarrado"},
    "else":T("""Você sobe uns vinte passos. O frio entra pela pele, depois pelos pensamentos, e de repente você não lembra por que veio, nem de onde. Quando dá por si, está parada de novo na bifurcação, com o coração batendo. Lá em cima mora alguma coisa que apaga as lembranças, e você não tem nada que a proteja dele.""")},
  "oeste":{"to":"salgueiro","label":"atalho","aliases":["atalho","desvio","faiscas"],"hidden":True,"when":{"flag":"pere-ofereceu"},
    "text":T("""Você segue as faíscas. É um caminho bonito, quente, que não sobe nada. Dá uma volta, outra, outra mais... e as faíscas se apagam todas de uma vez. Você está de volta à beira do lago, junto ao seu salgueiro, e de muito longe chega a risada do Perelesnyk. Atalho, ele disse.""")}}}
L["rocha"]={"name":"A Rocha Negra","nouns":["rocha"],"art":"rocha",
 "description":[{"when":{"flag":"cotovia-na-fenda"},"text":T("""O alto do morro. A rocha negra se abre numa fenda funda, e lá dentro, aninhada na geada, está a sua cotovia de massa, ainda morna. A sombra no fundo recuou. Lá embaixo, a floresta espera, quieta. Ao sul, a trilha desce.""")},
  {"text":T("""O alto do morro. A rocha negra se abre numa fenda funda, coberta de geada em forma de samambaia. Lá no fundo, uma sombra sem rosto está sentada, e dela sai o frio que segura a floresta inteira. Você sente que ele quer que você esqueça; o fio vermelho no pulso aperta um pouco e você não esquece. Ao sul, a trilha desce.""")}],
 "exits":{"sul":{"to":"trilha","aliases":["trilha"]}}}

I={}
def item(id, name, nouns, at, desc, portable=True, **kw):
    d={"name":name,"nouns":nouns,"at":at,"portable":portable,"description":desc}
    d.update(kw); I[id]=d
# Salgueiro
item("salgueiro-arvore","o salgueiro",["salgueiro","arvore","salgueira","galhos","casca"],"salgueiro",
 T("""Sua árvore. Os galhos compridos caem até o chão e balançam sem vento. Ela sempre teve muito a dizer, se alguém perguntar."""),False,label="salgueiro")
item("ramo","um ramo de salgueiro",["ramo","galho","vara","varinha"],"salgueiro",
 [{"when":{"has":"ramo"},"text":T("""Um ramo fino e comprido do seu salgueiro, verde por dentro. Na primavera, as crianças da aldeia cortam ramos assim para fazer apitos.""")},
  {"text":T("""Um ramo comprido que o salgueiro deixou cair aos seus pés. Parece de propósito.""")}],adjectives=["salgueiro","comprido"])
# Lago
item("gelo-lago","o gelo do lago",["gelo","lago"],"lago",T("""Grosso, cinzento, rachado. Debaixo dele, nada se mexe."""),False,label="gelo")
item("ninho","o ninho de cegonha",["ninho","betula","arvore morta"],"lago",
 [{"when":{"flag":"pena-caiu"},"text":T("""Um ninho de cegonha vazio no alto da bétula morta. As cegonhas deviam estar de volta. Não estão.""")},
  {"text":T("""Um ninho de cegonha no alto da bétula morta, vazio. Presa nas varetas, uma pena branca comprida balança ao vento. Alto demais para a mão, mas não para uma coisa comprida.""")}],False,label="ninho",adjectives=["cegonha"])
item("pena-alta","a pena no ninho",["pena"],"lago","Uma pena branca presa no ninho, lá no alto. A mão não chega.",False,visibleWhen={"not":{"flag":"pena-caiu"}},clickable=False)
item("pena","uma pena de cegonha",["pena"],"lago",T("""Uma pena branca de ponta preta, comprida e macia. Faz cócegas só de olhar."""),visibleWhen={"flag":"pena-caiu"},adjectives=["branca","cegonha"])
item("kuts","o Kuts",["kuts","diabinho","diabo","capeta","diabrete"],"lago",
 [{"when":{"has":"faquinha"},"text":T("""O Kuts, um diabinho do tamanho de um gato, com rabo de pincel e chapéu de pele maior que a cabeça. Ele aponta para a sua faquinha e ri.""")},
  {"text":T("""O Kuts, um diabinho do tamanho de um gato, com rabo de pincel e chapéu de pele maior que a cabeça. Está sentado no gelo jogando pinhas para cima, e no cinto dele brilha uma faquinha. Mais travessura que maldade, dizem.""")}],False,label="Kuts")
item("faquinha","uma faquinha",["faquinha","faca","canivete","lamina"],NONE,T("""A faquinha do Kuts, de cabo de osso. Afiada o bastante para descascar um ramo."""))
item("apito","um apito de salgueiro",["apito","flauta","assobio"],NONE,T("""Um apito de casca de salgueiro, ainda úmido. Quando você sopra, sai um som fino e verde, igualzinho a um pássaro."""),adjectives=["salgueiro"])
# Rio
item("vodyanyk","o Vodyanyk",["vodyanyk","rosto","velho do rio","barbudo","senhor do rio","vodianik"],"rio",
 [{"when":{"flag":"rio-solto"},"text":T("""O Vodyanyk, senhor do rio e do moinho: barba de musgo, pés de pato, cachimbo aceso. Parece quase satisfeito, o que nele é raro.""")},
  {"when":{"flag":"vody-acordado"},"text":T("""O Vodyanyk, senhor do rio e do moinho, sentado num buraco no gelo com a barba pingando. Tem um cachimbo vazio na boca e cara de quem foi acordado do jeito errado.""")},
  {"text":T("""Um rosto enorme debaixo do gelo, de barba comprida e verde. É o Vodyanyk, o senhor do rio, dormindo um sono que não devia estar dormindo. De vez em quando, sobe uma bolha.""")}],False,label="Vodyanyk")
item("roda","a roda do moinho",["roda","moinho"],"rio",
 [{"when":{"flag":"rio-solto"},"text":"A roda gira, pingando, e o moinho inteiro estala de alegria."},
  {"text":"Uma roda de madeira presa no gelo, com barbas de gelo penduradas nas pás."}],False,label="moinho")
item("rio-agua","o rio",["rio","agua","correnteza"],"rio",
 [{"when":{"flag":"rio-solto"},"text":"Água escura, fria e corrente. Viva de novo."},
  {"text":"Água presa em gelo transparente. Nem uma gota corre."}],False,label="rio")
item("vassoura","uma vassoura de giesta",["vassoura","giesta"],"rio",T("""Uma vassoura de galhos de giesta amarrados, encostada na porta do moinho. Coisa de quem gostava de casa limpa."""))
# Choupana
item("zlydni","os Zlydni",["zlydni","criaturas","criaturinhas","espiritos","bichinhos","miseria"],"choupana",
 T("""Uma dúzia de criaturinhas cinzentas, magras, de olhos tristes e dedos compridos. Reviram os cestos, sujam o chão, rasgam os panos. São os Zlydni. Dizem que entram onde a casa está suja e abandonada, e que não aguentam casa limpa."""),False,visibleWhen={"not":{"flag":"zlydni-fora"}},label="Zlydni")
item("forno","o forno",["forno","fogao","pich","lareira"],"choupana",
 [{"when":{"flag":"forno-aceso"},"text":"O forno de barro branco, aceso. O calor enche a choupana inteira."},
  {"when":{"flag":"zlydni-fora"},"text":"Um forno grande de barro branco. Lá dentro há lenha arrumada e cinza velha. Está frio."},
  {"text":"Um forno grande de barro branco, coberto de fuligem e de Zlydni."}],False,label="forno")
item("prateleira","a prateleira",["prateleira","estante"],"choupana",T("""Uma prateleira de madeira com as coisas que o moleiro deixou para trás."""),False,visibleWhen={"flag":"zlydni-fora"},label="prateleira")
item("tabaco","uma bolsinha de tabaco",["tabaco","bolsinha","bolsa","fumo"],"choupana",T("""Uma bolsinha de linho bordado, cheia de tabaco escuro. Cheira a moleiro."""),visibleWhen={"flag":"zlydni-fora"})
item("passarinho","um passarinho de barro",["passarinho","passaro","brinquedo"],"choupana",T("""Um passarinho de barro pintado, de rabo comprido. Soprando pelo rabo, ele canta. Brinquedo de criança, desses que se vendem em feira."""),visibleWhen={"flag":"zlydni-fora"},adjectives=["barro","pintado"])
item("farinha","um saco de farinha",["farinha","saco"],"choupana",T("""Um saco pequeno de farinha de trigo, seca e branca."""),visibleWhen={"flag":"zlydni-fora"})
item("pederneira","uma pederneira",["pederneira","fuzil","isqueiro","pedra de fogo"],"choupana",T("""Uma pedra e um pedaço de aço. Bata um no outro e saem faíscas."""),visibleWhen={"flag":"zlydni-fora"})
item("massa","uma bola de massa",["massa","bola","bolinha"],NONE,T("""Massa de farinha e água do rio, macia e fria. Suas mãos querem dar forma a ela."""),adjectives=["farinha"])
item("cotovia","uma cotovia de massa",["cotovia","pao","paozinho"],NONE,T("""Um pãozinho em forma de cotovia, de asas abertas, dourado e ainda morno. Do jeito que as moças da aldeia faziam para chamar a primavera."""),adjectives=["massa","assada"])
# Carvalho
item("carvalho-arvore","o carvalho",["carvalho","tronco"],"carvalho",T("""Um carvalho tão grosso que nem dez Mavkas de mãos dadas o abraçariam. Na base, um oco escuro, alto como uma porta."""),False,label="carvalho")
item("oco","o oco",["oco","buraco","porta"],"carvalho",
 [{"when":{"flag":"lisovyk-acordado"},"text":"O oco do carvalho, agora vazio. Cheira a cogumelo e a casa."},
  {"text":T("""Lá dentro, encolhido no escuro, há um monte de musgo e casca que parece... respirar. Devagarinho. Um nariz comprido, uma barba de líquen. É o Lisovyk, o guardião da floresta, dormindo um sono que não é o dele. Você chama: nada. Sacode: nada. Ele parece estar esperando um som que não vem.""")}],False,label="oco")
item("lisovyk","o Lisovyk",["lisovyk","guardiao","velho","lisovik"],"carvalho",T("""O Lisovyk, velho guardião da floresta: barba de líquen, casaco de casca, olhos de musgo molhado. Rabugento e bom, como avô."""),False,visibleWhen={"flag":"lisovyk-acordado"},label="Lisovyk")
# Pântano
item("potercha","os Potercha",["potercha","criancas","crianca","luzes","luzinhas","poterchata"],"pantano",
 [{"when":{"flag":"potercha-brincaram"},"text":"As luzinhas giram em roda em volta do passarinho de barro, cantando junto com ele."},
  {"text":T("""Três luzinhas que, se você olha de canto de olho, são três crianças de camisola branca, de mãos dadas. São os Potercha, almas de crianças que o pântano guardou. Sabem muitos segredos, mas só pensam em brincar.""")}],False,label="Potercha")
# Trilha
item("perelesnyk","o Perelesnyk",["perelesnyk","rapaz","faiscas","fogo","perelesnik"],"trilha",T("""O Perelesnyk: cabelo de fogo, camisa vermelha bordada, uma chama dançando na palma da mão. É bonito de um jeito que dá vontade de seguir. Por isso mesmo."""),False,label="Perelesnyk")
item("fio","um fio vermelho",["fio","linha","fita"],NONE,
 [{"when":{"flag":"fio-amarrado"},"text":"O fio vermelho amarrado no seu pulso."},
  {"text":T("""Um fio de lã vermelha. Amarrado no pulso, dizem as avós, protege de mau-olhado e de esquecer quem se é.""")}],adjectives=["vermelho"])
# Rocha
item("fenda","a fenda",["fenda","rocha","pedra","geada"],"rocha",
 [{"when":{"flag":"cotovia-na-fenda"},"text":"A cotovia de massa está lá dentro, quentinha, e a geada em volta dela começou a pingar."},
  {"text":"Uma fenda funda na rocha, forrada de geada. É de lá que vem o frio."}],False,label="fenda")
item("sombra","a sombra",["sombra","vulto","esquecimento","frio"],"rocha",T("""Você olha para a sombra e por um instante não lembra o próprio nome. Aquele que Mora na Rocha. Ninguém o vê inteiro. Ele não prende a primavera com força: prende com esquecimento."""),False,label="sombra")

R=[]
def rule(**kw): R.append(kw)
# --- tutorial e salgueiro
rule(id="salgueiro-fala-1",verb=["falar"],object="salgueiro-arvore",when={"not":{"flag":"falou-salgueiro"}},
 text=T("""Você encosta a testa na casca. — Filha — range o salgueiro —, a primavera não veio. O rio está preso, o Lisovyk não responde, as aves não voltaram. Alguma coisa está segurando o mundo. Vá ver o que é. Leve um ramo meu: salgueiro sempre serve para alguma coisa. E se ficar perdida, chame por mim (o botão DICA). O vento me traz a sua voz."""),
 do=[{"set":{"falou-salgueiro":True}}])
rule(id="salgueiro-fala-2",verb=["falar"],object="salgueiro-arvore",text=T("""— Vá, filha. E quando precisar, peça uma DICA: eu sussurro."""))
rule(id="nao-arrancar-salgueiro",verb=["pegar","quebrar","mover","puxar"],object="salgueiro-arvore",text="Arrancar a própria casa? Melhor não.")
# --- lago: pena
rule(id="pena-alta",verb=["pegar"],object=["ninho","pena-alta"],text="O ninho está alto demais. A mão não chega, mas uma coisa comprida chegaria.")
rule(id="ramo-ninho",verb=["usar","empurrar","tocar","bater","quebrar","mover","puxar"],object="ramo",**{"with":["ninho","pena-alta"]},when={"not":{"flag":"pena-caiu"}},
 text="Você estica o ramo, cutuca o ninho uma, duas vezes... e a pena branca se solta e desce rodopiando até os seus pés.",
 do=[{"set":{"pena-caiu":True}}],**{"else":"O ninho já não tem mais nada para dar."})
rule(id="ramo-ninho-so",verb=["usar","empurrar","tocar","bater","quebrar","mover","puxar"],object="ninho",when={"not":{"flag":"pena-caiu"}},text="Você pula, estica o braço... nada. O ninho está alto demais para a mão.")
rule(id="gelo-lago",verb=["quebrar","usar","empurrar","tocar"],object="gelo-lago",text="Você bate no gelo. Ele nem ouve.")
# --- kuts
rule(id="kuts-fala-1",verb=["falar"],object="kuts",when={"not":{"flag":"kuts-trocou"}},
 text=T("""— Bom dia, folhinha verde! — diz o Kuts, sem parar de jogar as pinhas. — Que tédio, esse inverno que não acaba. Eu tinha um plano ótimo, uma travessura de primeira, mas me falta uma coisa: uma pena. Comprida. De cegonha, de preferência. Por uma dessas eu dava até a minha faquinha. Pra quê? Segredo. Hi hi."""),
 do=[{"art":"kuts"}])
rule(id="pegar-faquinha-kuts",verb=["pegar"],object="faquinha",when={"not":{"flag":"kuts-trocou"}},text="O Kuts não larga a faquinha nem por decreto.")
rule(id="dar-pena-kuts",verb=["dar","usar","mostrar"],object="pena",**{"with":"kuts"},when={"has":"pena"},
 text=T("""Os olhos do Kuts brilham. — Ah, perfeita! — Ele agarra a pena, joga a faquinha no seu colo e sai correndo pelo gelo na direção do rio, rindo baixinho. — O velho barbudo vai ver só!"""),
 do=[{"consume":"pena"},{"take":"faquinha"},{"set":{"kuts-trocou":True}},{"move":{"kuts":NONE}},{"art":"kuts"}],**{"else":"Você precisa estar com a pena na mão."})
rule(id="dar-coisa-kuts",verb=["dar","mostrar"],object=["ramo","vassoura","tabaco","passarinho","farinha","pederneira","massa","cotovia","fio","apito"],**{"with":"kuts"},text="— Isso? — O Kuts torce o nariz. — Eu quero uma pena. Comprida. Pena!")
rule(id="kuts-no-rio",on="enter",at="rio",once=True,when={"flag":"kuts-trocou"},
 text=T("""No meio do rio, o Kuts está deitado de barriga no gelo, enfiando a pena por uma rachadura e fazendo cócegas no nariz do rosto barbudo lá embaixo. O rosto se franze, se franze mais... e ATCHIM! O espirro arrebenta o gelo num buraco redondo. O Kuts sai voando, gargalhando, e some na floresta. Do buraco sobe, pingando e furioso, o Vodyanyk."""),
 do=[{"set":{"vody-acordado":True}},{"art":"vodyanyk"}])
# --- faquinha + ramo
rule(id="fazer-apito",verb=["usar","cortar","descascar","fazer","entalhar"],object="faquinha",**{"with":"ramo"},when=[{"has":"faquinha"},{"has":"ramo"}],
 text=T("""Você corta um pedaço do ramo, bate de leve na casca até ela soltar, faz um entalhe e uma boquinha. Ninguém te ensinou: suas mãos lembram sozinhas. Você sopra, e sai um som fino e verde, igualzinho a um pássaro. Um apito de salgueiro."""),
 do=[{"consume":"ramo"},{"take":"apito"}],**{"else":"Melhor estar com os dois na mão."})
rule(id="faquinha-gelo",verb=["usar","quebrar","cortar"],object="faquinha",**{"with":["gelo-lago","rio-agua","vodyanyk"]},text="A faquinha arranha o gelo e escorrega. Gelo assim, só um espirro de gigante quebra.")
# --- vodyanyk
rule(id="vody-dorme",verb=["falar","acordar","tocar","empurrar","quebrar"],object=["vodyanyk","rio-agua"],when={"not":{"flag":"vody-acordado"}},
 text="Você bate no gelo e chama. O rosto lá embaixo nem pisca; sobe uma bolha preguiçosa. Seria preciso alguma coisa bem irritante para acordar esse aí.")
rule(id="vody-fala",verb=["falar"],object="vodyanyk",when={"not":{"flag":"rio-solto"}},
 text=T("""— Quem me acordou foi aquele capeta, mas quem está na minha frente é você — resmunga o Vodyanyk, mordendo o cachimbo vazio. — Quer o rio solto? Todo mundo quer. O frio que veio da Rocha prendeu tudo, e eu sozinho não tenho força pra quebrar. Mas com um cachimbo cheio, quem sabe... O moleiro sempre me deixava um punhado de tabaco na pedra da margem. Morava na choupana aqui embaixo. Agora quem mora lá são os Zlydni, e de Zlydni ninguém ganha nada. Tudo tem preço, menina. O meu é tabaco."""),
 do=[{"art":"vodyanyk"}])
rule(id="vody-fala-depois",verb=["falar"],object="vodyanyk",
 text=T("""— Tabaco bom — diz o Vodyanyk, soltando fumaça. — Já fiz a minha parte. Agora a primavera é com você e com aquela Rocha. E se encontrar o Lisovyk, diga que ele me deve uma visita."""),do=[{"art":"vodyanyk"}])
rule(id="dar-tabaco",verb=["dar","usar","mostrar"],object="tabaco",**{"with":"vodyanyk"},when=[{"has":"tabaco"},{"flag":"vody-acordado"}],
 text=T("""O Vodyanyk arranca a bolsinha da sua mão, enche o cachimbo, acende numa faísca que tira da própria barba e dá uma tragada comprida. A fumaça sai verde. — Agora sim. — Ele se levanta, mergulha, e o rio inteiro geme. O gelo racha de margem a margem, se parte em placas, e a água volta a correr, escura e apressada. A roda do moinho dá um tranco e começa a girar."""),
 do=[{"consume":"tabaco"},{"set":{"rio-solto":True}},{"art":"vodyanyk"}],**{"else":"O Vodyanyk ainda dorme debaixo do gelo."})
rule(id="dar-coisa-vody",verb=["dar","mostrar"],object=["ramo","vassoura","passarinho","farinha","pederneira","massa","cotovia","fio","apito","pena","faquinha"],**{"with":"vodyanyk"},
 when={"flag":"vody-acordado"},text="— E eu lá quero isso? — O Vodyanyk bate o cachimbo vazio no joelho. — Tabaco, menina.",**{"else":"Ele dorme debaixo do gelo."})
# --- zlydni
rule(id="zlydni-fala",verb=["falar"],object="zlydni",
 text=T("""— Casa suja, casa nossa! — cantam os Zlydni, jogando cinza para cima. — Ninguém varre, ninguém lava, ninguém liga! Que lindo! Que lindo!"""),do=[{"art":"zlydni"}])
rule(id="zlydni-pegar",verb=["pegar","empurrar","quebrar","mover","puxar"],object="zlydni",text="Você tenta agarrar um; escapa outro, e mais dois sobem no seu cabelo. Na força não vai.")
rule(id="varrer",verb=["usar","varrer","limpar"],object="vassoura",at="choupana",when=[{"has":"vassoura"},{"not":{"flag":"zlydni-fora"}}],
 text=T("""Você começa a varrer. Primeiro a cinza, depois os cacos, depois os panos. Os Zlydni guincham: — Não! Limpo não! Limpo não! — A cada vassourada eles encolhem, e quando o chão aparece, liso e varrido, saem todos em fila pela fresta da porta, resmungando, e somem na neve. A choupana respira. Na prateleira, aparecem as coisas que o moleiro esqueceu."""),
 do=[{"set":{"zlydni-fora":True}}],**{"else":"Você varre um pouco. Já está limpo."})
rule(id="varrer-com",verb=["varrer","limpar"],at="choupana",when=[{"has":"vassoura"},{"not":{"flag":"zlydni-fora"}}],text=R[-1]["text"],do=[{"set":{"zlydni-fora":True}}])
rule(id="varrer-sem",verb=["varrer","limpar"],at="choupana",when={"not":{"flag":"zlydni-fora"}},text="Varrer com o quê? Com as mãos só se espalha a cinza.")
rule(id="vassoura-fora",verb=["usar","varrer","limpar"],object="vassoura",text="Você varre um pouco de neve. Fica bonito, mas não serve para nada aqui.")
# --- forno e massa
rule(id="acender-forno",verb=["usar","ligar","acender","bater"],object="pederneira",**{"with":"forno"},when=[{"has":"pederneira"},{"not":{"flag":"forno-aceso"}}],
 text="Você bate a pedra no aço junto da lenha. Uma faísca, duas... a palha pega, a lenha estala e o forno se acende, enchendo a choupana de calor.",
 do=[{"set":{"forno-aceso":True}}],**{"else":"O forno já está aceso."})
rule(id="pederneira-so",verb=["usar","ligar","acender","bater"],object="pederneira",text="Faíscas saltam e morrem no ar. Precisaria de lenha para pegar fogo.")
rule(id="fazer-massa",verb=["usar","misturar","molhar","colocar"],object="farinha",**{"with":"rio-agua"},when=[{"has":"farinha"},{"flag":"rio-solto"}],
 text="Você abre o saco na beira do rio e junta água corrente, pouco a pouco, mexendo com os dedos. Sai uma bola de massa macia e fria.",
 do=[{"consume":"farinha"},{"take":"massa"}],**{"else":"O rio está todo preso no gelo. Não há uma gota de água correndo."})
rule(id="farinha-gelo",verb=["usar","misturar","molhar","colocar"],object="farinha",**{"with":["gelo-lago","forno","fenda"]},text="Farinha precisa de água, e água que corre. Aqui não tem.")
rule(id="assar",verb=["usar","colocar","assar","cozinhar"],object="massa",**{"with":"forno"},when=[{"has":"massa"},{"flag":"forno-aceso"}],
 text=T("""Suas mãos dão forma à massa sem pedir licença: um corpinho, uma cabeça, duas asas abertas, um rabinho. Uma cotovia. Você a coloca no forno, e quando tira, ela está dourada e cheirando a pão. Era assim que as moças da aldeia chamavam as aves de volta."""),
 do=[{"consume":"massa"},{"take":"cotovia"}],**{"else":"O forno está frio como pedra."})
rule(id="comer-cotovia",verb=["comer"],object=["cotovia","massa"],text="Dá vontade. Mas não é para você.")
# --- potercha
rule(id="potercha-fala",verb=["falar"],object="potercha",when={"not":{"flag":"potercha-brincaram"}},
 text=T("""As luzinhas rodeiam você, rindo. — Brinca com a gente! Brinca! — Vocês sabem onde está o Lisovyk? — A gente sabe tudo! Mas só conta pra quem brinca. A gente quer um passarinho que canta! A gente tinha um, de barro, mas a água levou..."""),do=[{"art":"potercha"}])
rule(id="potercha-fala-depois",verb=["falar"],object="potercha",
 text="— O velho dorme no oco e só acorda com voz de salgueiro! — repetem as luzinhas. — E amarra o fio, Mavka, amarra o fio!",do=[{"art":"potercha"}])
rule(id="dar-passarinho",verb=["dar","usar","mostrar"],object="passarinho",**{"with":"potercha"},when={"has":"passarinho"},
 text=T("""As luzinhas param de pular. Uma delas sopra o rabo do passarinho, e ele canta. Elas gritam de alegria e fazem roda em volta dele. — Agora a gente conta! O Lisovyk está dormindo no oco do carvalho desde que o frio chegou. Ele só acorda com voz de salgueiro, todo mundo sabe! — E uma delas põe na sua mão um fio de lã vermelha. — Pra subir na Rocha. Amarra no pulso. Quem usa fio vermelho não esquece quem é. A gente esqueceu, por isso estamos aqui."""),
 do=[{"consume":"passarinho"},{"take":"fio"},{"set":{"potercha-brincaram":True}},{"art":"potercha"}])
rule(id="apito-potercha",verb=["usar","tocar","soprar"],object="apito",at="pantano",when={"has":"apito"},
 text="As luzinhas dançam um pouco com o som. — Bonito! Mas é seu. A gente quer um passarinho pra gente, que cante sozinho!")
rule(id="dar-coisa-potercha",verb=["dar","mostrar"],object=["ramo","vassoura","tabaco","farinha","pederneira","massa","cotovia","apito","pena","faquinha"],**{"with":"potercha"},
 text="— Isso não canta! — dizem as luzinhas, decepcionadas. — A gente quer um passarinho!")
rule(id="passarinho-soprar",verb=["usar","tocar","soprar"],object="passarinho",when={"has":"passarinho"},text="Você sopra o rabo do passarinho de barro e ele trina, alegre. Brinquedo de criança.")
# --- lisovyk
rule(id="acordar-lisovyk",verb=["usar","tocar","soprar"],object="apito",at="carvalho",when=[{"has":"apito"},{"not":{"flag":"lisovyk-acordado"}}],
 text=T("""Você sopra o apito de salgueiro diante do oco. O som fino entra no escuro como um pássaro que volta para casa. O monte de musgo estremece, espirra, se desenrola... e de dentro do carvalho sai, rangendo todas as juntas, o Lisovyk, o velho guardião da floresta. — Salgueiro... — ele resmunga, esfregando os olhos. — Só podia ser você, menina."""),
 do=[{"set":{"lisovyk-acordado":True}},{"art":"lisovyk"}])
rule(id="apito-lisovyk-acordado",verb=["usar","tocar","soprar"],object="apito",at="carvalho",text="O Lisovyk tapa os ouvidos. — Já acordei, já acordei!")
rule(id="lisovyk-dorme",verb=["falar","acordar","empurrar","tocar","puxar"],object=["oco","carvalho-arvore"],when={"not":{"flag":"lisovyk-acordado"}},
 text="Você chama, sacode o musgo, cutuca. O velho só respira, devagar. Parece estar esperando um som que não vem, um som de primavera.")
rule(id="passarinho-lisovyk",verb=["usar","tocar","soprar"],object="passarinho",at="carvalho",when={"not":{"flag":"lisovyk-acordado"}},
 text="O passarinho de barro trina. O musgo nem se mexe. Barro é coisa de gente; o velho só escuta a floresta.")
rule(id="lisovyk-fala",verb=["falar"],object="lisovyk",
 text=T("""O Lisovyk se apoia no cajado. — Escuta bem, que eu não gosto de repetir. Lá no alto da Rocha Negra mora Aquele que Mora na Rocha. Ele não prende a primavera com força: prende com esquecimento. A floresta esqueceu como chamar as aves, e sem aves a primavera não acha o caminho. As moças da aldeia sabiam: faziam cotovias de massa, assavam no forno e levavam para chamar as aves de volta. Leva uma cotovia lá em cima, na fenda da Rocha, e chama a primavera com a sua voz de salgueiro. Eu abro a trilha ao norte do lago. Mas não sobe sem proteção, que ele faz a gente esquecer até o próprio nome. E não dá ouvidos ao Perelesnyk."""),
 do=[{"art":"lisovyk"}])
# --- fio
rule(id="amarrar-fio",verb=["usar","amarrar","vestir","colocar","prender"],object="fio",when=[{"has":"fio"},{"not":{"flag":"fio-amarrado"}}],
 text="Você amarra o fio vermelho no pulso com três nós, como as avós fazem. Na mesma hora, o seu nome fica mais firme dentro de você.",
 do=[{"set":{"fio-amarrado":True}},{"move":{"fio":NONE}}],**{"else":"O fio já está no seu pulso."})
# --- perelesnyk
rule(id="pere-fala",verb=["falar"],object="perelesnyk",
 text=T("""— Mavka — diz o Perelesnyk, e o seu nome na boca dele soa quente. — Pra que subir até aquela pedra fria? Vem por aqui, pelas minhas faíscas. É um atalho. Chega mais rápido, chega quentinha. Confia em mim."""),
 do=[{"set":{"pere-ofereceu":True}},{"art":"perelesnyk"}])
rule(id="pere-pegar",verb=["pegar","tocar","empurrar"],object="perelesnyk",text="A mão dele queima de um jeito gostoso. Você puxa a sua de volta, rápido.")
rule(id="dar-coisa-pere",verb=["dar","mostrar"],object=["ramo","vassoura","tabaco","passarinho","farinha","pederneira","massa","cotovia","apito","pena","faquinha"],**{"with":"perelesnyk"},
 text="— Guarda isso — ele sorri. — Eu só quero que você venha comigo.")
# --- rocha
rule(id="sombra-fala",verb=["falar","examinar","olhar"],object="sombra",
 text=T("""Uma voz sem som sai da fenda: esquece... esquece... para que primavera... dorme... O fio vermelho aperta o seu pulso, e você lembra: você é Mavka, do salgueiro, e veio buscar a primavera."""),do=[{"art":"aquele"}])
rule(id="cotovia-fenda",verb=["usar","colocar","dar","deixar"],object="cotovia",**{"with":["fenda","sombra"]},when={"has":"cotovia"},
 text=T("""Você ajeita a cotovia de massa dentro da fenda, bem no meio da geada. Ela ainda está morna. Em volta dela, as samambaias de gelo começam a pingar, e a sombra lá no fundo recua um palmo, como quem lembra de alguma coisa. Falta chamar."""),
 do=[{"consume":"cotovia"},{"set":{"cotovia-na-fenda":True}}])
rule(id="final",verb=["usar","tocar","soprar","chamar","cantar"],object="apito",at="rocha",when=[{"has":"apito"},{"flag":"cotovia-na-fenda"}],
 text="Você leva o apito de salgueiro à boca e sopra com toda a força que o inverno deixou em você.",do=[{"end":"primavera"}])
rule(id="apito-rocha-cedo",verb=["usar","tocar","soprar","chamar","cantar"],object="apito",at="rocha",
 text="O som bate na pedra e volta, magrinho. A Rocha não lembra de nada. Falta alguma coisa ali na fenda, alguma coisa que lembre a primavera.")
rule(id="cantar-rocha",verb=["cantar","chamar"],at="rocha",text="Sua voz sai fininha e o frio a engole. Precisa de uma voz mais forte, de salgueiro.")
# --- apito genérico
rule(id="apito-generico",verb=["usar","tocar","soprar"],object="apito",when={"has":"apito"},text="Você sopra o apito. Um trinado verde corre pela floresta e volta sem resposta. Aqui não tem quem precise ouvir.")
rule(id="largar-coisas-rocha",verb=["largar"],object="cotovia",at="rocha",text="Na neve, não. O lugar dela é na fenda.")

endings={"primavera":{"title":"A Primavera","art":"amanhecer","text":T("""O trinado sai do apito, entra na fenda, bate na cotovia de massa, e a cotovia canta de volta. Não é eco: é um canto de verdade, de pássaro vivo. A geada da fenda estala, a sombra se desfaz como névoa ao sol, e o frio que segurava a floresta solta o fôlego de uma vez.
Lá de baixo vem um estrondo comprido: o gelo do lago se partindo. O rio já corria; agora corre a floresta inteira. Das bétulas pinga água, dos galhos brotam botões, e do sul, em fila, voltam as cegonhas.
Quando você desce, o dia está nascendo. O seu salgueiro está coberto de penugem prateada, e na grama da margem apareceram as primeiras campainhas-de-inverno. As placas de gelo rodam devagar na água azul.
E então, de muito longe, do lado da aldeia, vem um som que você nunca ouviu. Uma flauta. Alguém está tocando, e a melodia atravessa o lago e entra direto no seu peito, como se sempre tivesse morado lá.
Mavka fica parada, ouvindo.""")+"\n\n"+"Aqui termina o prelúdio. A canção da floresta começa agora."}}

def A(id,file,w,h,scene,role): return {"file":f"art/{file}.jpg","width":w,"height":h,"status":"final","scene":scene,"role":role}
art={
 "mavka":A("mavka","mavka",600,800,"intro","retrato de abertura"),
 "salgueiro":A("salgueiro","salgueiro",800,600,"salgueiro","cenário"),
 "lago":A("lago","lago",800,600,"lago","cenário"),
 "rio":A("rio","rio",800,600,"rio","cenário"),
 "choupana":A("choupana","choupana",800,600,"choupana","cenário limpo"),
 "zlydni":A("zlydni","zlydni",800,600,"choupana","cenário com Zlydni"),
 "carvalho":A("carvalho","carvalho",800,600,"carvalho","cenário"),
 "pantano":A("pantano","pantano",800,600,"pantano","cenário"),
 "trilha":A("trilha","trilha",800,600,"trilha","cenário"),
 "rocha":A("rocha","rocha",800,600,"rocha","cenário"),
 "kuts":A("kuts","kuts",600,800,"lago","retrato"),
 "vodyanyk":A("vodyanyk","vodyanyk",600,800,"rio","retrato"),
 "lisovyk":A("lisovyk","lisovyk",600,800,"carvalho","retrato"),
 "potercha":A("potercha","potercha",800,600,"pantano","retrato"),
 "perelesnyk":A("perelesnyk","perelesnyk",600,800,"trilha","retrato"),
 "aquele":A("aquele","aquele",600,800,"rocha","retrato"),
 "amanhecer":A("amanhecer","amanhecer",800,600,"final","final exclusivo"),
}
hints=[
 {"id":"conhecer","when":{"not":{"flag":"falou-salgueiro"}},"text":[W("Eu estou bem aqui, filha. Fale comigo."),W("Toque em FALAR e depois na palavra salgueiro."),W("FALAR COM SALGUEIRO. E pegue o ramo que deixei cair: PEGAR RAMO.")]},
 {"id":"pena","when":{"not":{"flag":"kuts-trocou"}},"text":[W("O diabinho do lago quer alguma coisa. Coisa que voa, mas não está voando."),W("Tem uma pena no ninho da bétula, alta demais para a mão. Um ramo comprido alcança. Depois é só dar a pena a quem quer."),W("USAR RAMO COM NINHO, PEGAR PENA e DAR PENA PARA KUTS.")]},
 {"id":"apito","when":{"item":"apito","in":NONE},"text":[W("Uma faquinha e um ramo de salgueiro. Toda criança da aldeia sabe o que sai daí."),W("Na primavera, ramo de salgueiro vira apito."),W("USAR FAQUINHA COM RAMO.")]},
 {"id":"zlydni","when":{"not":{"flag":"zlydni-fora"}},"text":[W("A choupana rio abaixo guarda coisas úteis, mas está tomada por gente ruim."),W("Os Zlydni não aguentam casa limpa. Perto do moinho tem uma coisa que limpa."),W("Pegue a vassoura junto ao moinho e, na choupana, USAR VASSOURA.")]},
 {"id":"vody","when":{"not":{"flag":"rio-solto"}},"text":[W("O senhor do rio está acordado e de mau humor. Com ele, tudo tem preço."),W("Ele sente falta do que o moleiro lhe deixava. A choupana do moleiro agora está limpa."),W("Pegue o tabaco na choupana e DAR TABACO PARA VODYANYK.")]},
 {"id":"potercha","when":{"not":{"flag":"potercha-brincaram"}},"text":[W("As luzinhas do pântano sabem onde está o velho guardião, mas só contam para quem brinca."),W("Os Potercha querem um passarinho que cante. Na prateleira da choupana tem um."),W("DAR PASSARINHO PARA POTERCHA.")]},
 {"id":"lisovyk","when":{"not":{"flag":"lisovyk-acordado"}},"text":[W("O velho dorme no oco do carvalho e espera um som de primavera."),W("Só voz de salgueiro acorda o velho. Você tem uma."),W("No carvalho, USAR APITO.")]},
 {"id":"cotovia","when":[{"item":"cotovia","in":NONE},{"not":{"flag":"cotovia-na-fenda"}}],"text":[W("O Lisovyk contou como as moças da aldeia chamavam a primavera. Lembra?"),W("Uma cotovia de massa: farinha, água que corre e forno aceso."),W("USAR FARINHA COM RIO, levar a massa à choupana, USAR PEDERNEIRA COM FORNO e USAR MASSA COM FORNO.")]},
 {"id":"fio","when":{"not":{"flag":"fio-amarrado"}},"text":[W("Ninguém sobe à Rocha sem proteção contra o esquecimento."),W("Os Potercha te deram um fio vermelho por um motivo."),W("USAR FIO. Ele vai para o seu pulso.")]},
 {"id":"rocha","when":{"not":{"flag":"cotovia-na-fenda"}},"text":[W("A Rocha fica no alto da trilha, ao norte do lago. Ela esqueceu a primavera; ajude-a a lembrar."),W("A cotovia vai na fenda da Rocha."),W("Na Rocha Negra, USAR COTOVIA COM FENDA.")]},
 {"id":"chamar","when":{},"text":[W("Agora só falta chamar."),W("Com voz de salgueiro."),W("Na Rocha Negra, USAR APITO.")]},
]

CANON={"mostrar":"dar","bater":"quebrar","descascar":"cortar","entalhar":"cortar","fazer":None,"limpar":"varrer","molhar":"misturar",
 "cozinhar":"assar","vestir":"amarrar","prender":"amarrar","deixar":None,"cantar":"chamar"}
R2=[]
for r in R:
    if "verb" in r:
        vs=[]
        for v in r["verb"]:
            v=CANON.get(v,v)
            if v and v not in vs: vs.append(v)
        r["verb"]=vs
    w=r.get("with")
    if isinstance(w,list):
        for i,x in enumerate(w):
            r2=dict(r); r2["with"]=x; r2["id"]=f'{r["id"]}-{i}'; R2.append(r2)
    else: R2.append(r)
R=R2
def_={"format":"aw-adventure/1","meta":meta,"intro":intro,"start":{"location":"salgueiro"},"flags":flags,"locations":L,"items":I,
 "rules":R,"endings":endings,"art":art,"hints":hints,
 "testing":{"explore":{"drop":False}},"ui":{"theme":"livro","clearEachTurn":True,"moreLabel":"▸ toque para continuar","buttons":["olhar","pegar","usar","falar","dar","dica"]},
 "lexicon":{"verbs":{"cortar":["descascar","entalhar"],"varrer":["limpar"],"amarrar":["atar","prender"],"soprar":["assobiar","apitar"],
   "assar":["cozinhar"],"acender":[],"misturar":["amassar","sovar","molhar"],"chamar":["cantar"],"acordar":["despertar"]},"ignore":["pulso","favor"]},
 "messages":{"help":T("""Toque num verbo e depois numa palavra sublinhada, ou escreva o que quer fazer, em português simples: OLHAR, EXAMINAR NINHO, PEGAR RAMO, FALAR COM KUTS, USAR RAMO COM NINHO, DAR PENA PARA KUTS, IR NORTE (ou só N). Ficou sem ideia? Toque em DICA."""),
   "unknownVerb":"Não entendi essa. Tente algo como OLHAR, PEGAR, USAR X COM Y, DAR X PARA Y, FALAR COM ALGUÉM, IR NORTE, ou toque em DICA.",
   "noHint":"O salgueiro fica em silêncio. Talvez você já saiba o que fazer.",
   "youSee":"Aqui você vê {list}.","exits":"Caminhos: {list}.","noExits":"Nenhum caminho à vista."}}
json.dump(def_,open(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','..','adventures','mavka-preludio','adventure.json'),'w'),ensure_ascii=False,indent=1)
print(len(L),len(I),len(R))
