# CONTÉM SPOILERS. Gera adventures/nada-a-vista/adventure.json (fonte do texto de "Nada à Vista").
# Premissa: Álvaro. Trama, puzzles e texto: Claude.
#
# Regra de ouro das duas vozes (é a pista principal, não quebrar ao editar):
#   SALDANHA de verdade: chama Bia de "chefe", dá porcentagem com casa decimal, é seca.
#   A voz depois da queda (o mar): chama de "Bia", nunca dá número exato, é curiosa e carinhosa.
import json, os
INV='@inventario'; NONE='@nenhum'
def T(s): return ' '.join(s.split())
def P(*ps): return '\n\n'.join(T(p) for p in ps)
def V(*pairs):
    """Variantes: (condição ou None, texto)."""
    return [({"when":c,"text":T(t) if '\n\n' not in t else t} if c else {"text":T(t) if '\n\n' not in t else t}) for c,t in pairs]
def F(f,v=None): return {"flag":f} if v is None else {"flag":f,"is":v}
def N(c): return {"not":c}

meta={"id":"nada-a-vista","title":"NADA À VISTA","version":"1.0.0","kind":"aventura","scale":"M","language":"pt-BR",
 "search":"Aventura gráfica de texto com cara de Amiga: a exploradora Bia cai com a nave num planeta sem um metro de terra firme, com quatro implantes de segunda linha e uma inteligência artificial sarcástica. Verbos clicáveis ou parser em português.",
 "note":"CONTÉM SPOILERS. Presente: quem vai jogar não deve ler este arquivo."}

intro={"art":"queda","text":P(
"""Meu nome é Bia e eu procuro planeta para os outros morarem. O emprego é bom: silêncio, vista e nenhuma reunião. A tripulação da *Caramelo* somos eu e a SALDANHA, Sistema Autônomo de Logística, Diagnóstico, Análise, Navegação e Humor Ajustável. O ajuste do humor quebrou no primeiro mês.""".replace('*',''),
"""— Chefe, encontrei um planeta com oxigênio, temperatura agradável e zero habitantes — disse ela, hoje cedo. — Compatibilidade de 97,31%.""",
"""— E os outros 2,69%?""",
"""— Não tem chão, chefe. É só água. Achei que valia o suspense.""",
"""Foi aí que o motor tossiu. Depois a popa inteira se soltou, com o motor junto, e passou por nós acenando.""",
"""— Chefe, a probabilidade de um pouso suave é de 0,04%. Sugiro que a senhora segure em alguma coisa. Foi uma hon""",
"""E a voz dela cortou no meio da palavra. Depois veio o mar.""",
"""(Toque num verbo e depois numa palavra. USAR aceita dois objetos. Se preferir, escreva o que quer fazer, em português. DICA ajuda aos poucos, sem julgar. O jogo salva sozinho.)""")}

flags={"cinto":False,"mao":False,"ima":False,"furo":False,"cafe":False,"bomba":False,"branquia":False,"olho":False,"trilha":False,
 "caranguejo":False,"boiou":False,"motor":False,"luz":False,"quente":False,"gelo":False,"manta":False,"quadro":False,"abajur":False,
 "verdade":False,"instalada":False,"paz":False}
SALA_OK=[F("manta"),F("quadro"),F("abajur")]

# ===================================================================== LUGARES
L={}
def loc(id,name,nouns,desc,exits,art=None): L[id]={"name":name,"nouns":nouns,"art":art or id,"description":desc,"exits":exits}
PRESA="""Dou um impulso heroico para a frente e o cinto me devolve ao banco. A fivela travou na queda. Enquanto eu estiver presa aqui, meu mundo tem oitenta centímetros."""

loc("cabine","Cabine da Caramelo",["cabine","ponte"],V(
 (F("instalada"),"""A cabine, com todas as luzes acesas de novo. A caixa preta da SALDANHA está encaixada no painel e pisca com ar de quem tem opinião. O manche espera. Pela janela, o mar vai até onde a vista cansa. O alojamento fica atrás, a oeste; a escotilha do teto dá no casco."""),
 (F("verdade"),"""A cabine, torta e em silêncio. No painel tem um buraco quadrado, do tamanho exato da caixa que eu trouxe do fundo. Passei dias olhando para esse buraco sem perguntar o que faltava ali. O alojamento fica a oeste; a escotilha do teto dá no casco."""),
 (F("motor"),"""A cabine, com metade das luzes de volta e um radar apitando no painel. O alto-falante do teto continua mudo, e o buraco quadrado continua sendo um buraco. Atrás, a oeste, fica o alojamento. A escotilha do teto dá no casco."""),
 (F("cinto"),"""A cabine, inclinada uns quinze graus para o lado do azar. Metade do painel apagou e a outra metade pisca em vermelho. Tem um buraco quadrado onde alguma coisa foi arrancada na queda, e o alto-falante do teto está mudo. Atrás, a oeste, fica o alojamento. A escotilha do teto dá no casco."""),
 (None,"""Acordo de lado, o que já é um resumo. A cabine está inclinada, metade do painel apagou e a outra metade pisca em vermelho. O para-brisa mostra água na parte de baixo e céu violeta na de cima. Estou inteira, com um galo na testa, presa ao banco pelo cinto. Do meu lado, no painel, tem uma tomada que ainda dá sinal de vida.""")),
 {"oeste":{"to":"alojamento","aliases":["alojamento","quarto"],"label":"Alojamento","when":F("cinto"),"else":T(PRESA)},
  "cima":{"to":"casco","aliases":["escotilha","casco"],"label":"Escotilha (casco)","when":F("cinto"),"else":T(PRESA)},
  "fora":{"to":"casco","when":F("cinto"),"else":T(PRESA)}})

loc("alojamento","Alojamento",["alojamento","quarto","cozinha"],V(
 (None,"""Quarto, cozinha e sala de estar no mesmo cubículo; a corretora chamaria de conceito aberto. Tem o meu beliche, com uma gaveta embaixo, e uma bancada de cozinha onde sobreviveram poucas coisas, incluindo a cafeteira, graças a Deus. A cabine fica a leste. Uma escada desce para o porão, de onde vem barulho de água.""")),
 {"leste":{"to":"cabine","aliases":["cabine"],"label":"Cabine"},
  "baixo":{"to":"porao","aliases":["porao","escada"],"label":"Porão"}})
L["alojamento"]["description"]=V((F("bomba"),"""Quarto, cozinha e sala de estar no mesmo cubículo; a corretora chamaria de conceito aberto. Tem o meu beliche, com uma gaveta embaixo, e a bancada da cozinha com o que sobrou da minha vida doméstica. A cabine fica a leste. Uma escada desce para o porão, que já não faz barulho de aquário."""),
 (None,L["alojamento"]["description"][0]["text"]))

loc("porao","Porão",["porao"],V(
 (F("motor"),"""O porão, seco e aceso. A célula de empuxo ronrona dentro do motor reserva como um gato de duas toneladas. A bandeja continua grudada na parede, segurando o oceano com uma dignidade que eu não esperava de uma bandeja. A escada sobe para o alojamento."""),
 (F("bomba"),"""Sem a água, o porão mostra a que veio: o motor reserva, com um berço vazio no meio, e a bancada de análises, com o analisador piscando. A bandeja segura o oceano lá fora. A bomba soluça de satisfação. A escada sobe para o alojamento."""),
 (F("furo"),"""Água pela cintura, mas parou de subir: a bandeja está cumprindo o seu dever na parede. A bomba de porão está aqui, calada. Debaixo da água dá para ver o vulto do motor reserva e de uma bancada. A escada sobe para o alojamento."""),
 (None,"""Água pela cintura, e subindo. Entra em jato por um rasgo no casco, do tamanho de um prato, com um entusiasmo que ninguém pediu. A bomba de porão está presa na parede, calada. A escada sobe para o alojamento.""")),
 {"cima":{"to":"alojamento","aliases":["alojamento","escada"],"label":"Alojamento"}},
 art=[{"when":F("bomba"),"art":"porao-seco"},{"when":F("furo"),"art":"porao-tapado"},{"art":"porao"}])

loc("casco","Em cima do casco",["casco","convés"],V(
 (F("paz"),"""O casco da Caramelo balança de leve, como se alguém embalasse. O mar em volta está liso, e vigia cada movimento meu com a cara mais inocente do mundo. A escotilha desce para a cabine."""),
 (F("verdade"),"""O céu fechou. As ondas batem no casco sem ritmo, desencontradas, e nenhuma encosta em mim: chegam perto e desviam. Nunca vi um mar com vergonha. A escotilha desce para a cabine. Mergulhar agora, nem pensar."""),
 ({"item":"celula","in":"casco"},"""Estou em pé em cima da minha nave. Em volta, mar. Atrás do mar, mais mar. A célula de empuxo boia de colete, encostada no casco, tão parada que parece estacionada. A água é clara e dá para ver o recife lá embaixo. A escotilha desce para a cabine."""),
 (None,"""Estou em pé em cima da minha nave, que boia de lado como um cachorro preguiçoso. Em volta, mar. Atrás do mar, mais mar. Duas luas, nenhum passarinho, nenhum quiosque. A água é tão clara que dá para ver um recife lá embaixo. A escotilha desce para a cabine.""")),
 {"dentro":{"to":"cabine","aliases":["cabine","escotilha"],"label":"Cabine"},
  "baixo":{"to":"recife","aliases":["agua","mar","recife","mergulhar"],"label":"Mergulhar","when":[F("branquia"),N(F("verdade"))],
   "else":V((F("verdade"),"""Boto um pé na água e a água recua. Uma onda me empurra de volta para o casco, com cuidado, mas empurra. Lá para baixo ele não me quer mais. Ou não quer que eu veja como ele está."""),
     (None,"""Eu prendo a respiração por quarenta segundos, numa boa fase. O recife fica a uns trinta metros. A minha brânquia resolveria, se estivesse calibrada para a água daqui; sem isso, ela só me dá soluço."""))}},
 art=[{"when":F("paz"),"art":"casco"},{"when":F("verdade"),"art":"casco-tempestade"},{"art":"casco"}])
L["casco"]["nouns"]=["casco"]

loc("recife","Recife",["recife"],V(
 (F("motor"),"""O recife debaixo da nave: corais em forma de prato, de orelha, de guarda-chuva virado. Peixes de duas dimensões passam de perfil e somem quando viram de frente. Ao norte, a floresta de algas. Para baixo, o recife acaba de repente numa fossa, e é de lá que vem o sinal."""),
 (None,"""Respiro água. É tão estranho quanto parece e tem gosto de sopa fria. Em volta, corais em forma de prato, de orelha, de guarda-chuva virado. Peixes de duas dimensões passam de perfil e somem quando viram de frente. Ao norte começa uma floresta de algas. Para baixo, o recife acaba de repente numa fossa escura.""")),
 {"cima":{"to":"casco","aliases":["casco","superficie","nave"],"label":"Subir (casco)"},
  "norte":{"to":"algas","aliases":["algas","floresta"],"label":"Floresta de algas"},
  "baixo":{"to":"fossa","aliases":["fossa"],"label":"Fossa","when":F("motor"),
   "else":P("""Chego na beirada e olho para baixo. O preto não acaba.""",
    """— Aí não tem nada, Bia — diz a SALDANHA, depressa. — Pedra. Escuro. Mais pedra. Vamos ver os peixes?""",
    """Por enquanto ela tem razão: não vou descer num buraco sem saber o que estou procurando.""")}})

loc("algas","Floresta de algas",["algas","floresta"],V(
 (F("trilha"),"""As algas sobem do fundo até a luz, da altura de um prédio, todas iguais e balançando juntas. No meu olho direito, porém, um rastro de fluido da nave brilha em azul-piscina entre os troncos, indo para leste, com a legenda 'OFERTA IMPERDÍVEL' por cima. O recife fica ao sul."""),
 (None,"""As algas sobem do fundo até a luz, da altura de um prédio, todas iguais e balançando juntas como plateia de show. Não há caminho, só alga. Se a popa da nave caiu para estes lados, e caiu, passou por aqui deixando algum rastro que eu não enxergo. O recife fica ao sul; para leste, a floresta engrossa.""")),
 {"sul":{"to":"recife","aliases":["recife"],"label":"Recife"},
  "leste":{"to":"popa","aliases":["rastro","popa"],"label":"Entrar na floresta","when":F("trilha"),
   "else":P("""Entro entre as algas, sigo reto por vinte minutos e saio exatamente onde entrei.""",
     """— Você nada em círculos — comenta a SALDANHA. — Todo mundo faz isso, ou é por causa das pernas?""")}})

loc("popa","Destroços da popa",["popa","destrocos"],V(
 (F("boiou"),"""A popa da Caramelo, deitada na areia branca, já virou condomínio: cardume na chaminé, polvo no exaustor. No lugar da célula ficou um buraco. O caranguejo passeia de panela nova. A floresta fica a oeste."""),
 (F("caranguejo"),"""A popa da Caramelo, deitada na areia branca. O compartimento do motor está aberto, e lá dentro a célula de empuxo brilha em laranja, desocupada. O caranguejo experimenta a panela de vários ângulos, encantado. A floresta fica a oeste."""),
 (None,"""A popa da Caramelo, deitada na areia branca com a cara de quem pediu demissão. O compartimento do motor está aberto, e lá dentro brilha a célula de empuxo. Na frente dela, instalado como porteiro, um caranguejo do tamanho de um cachorro médio, espremido numa lata de tinta. A floresta fica a oeste.""")),
 {"oeste":{"to":"algas","aliases":["algas","floresta"],"label":"Floresta de algas"}})

loc("fossa","Fossa",["fossa"],V(
 (F("gelo"),"""O fundo da fossa, iluminado por uma propaganda de ração. No paredão, onde havia gelo, abre-se um arco redondo e liso. Pedra não faz isso sozinha. De lá de dentro vem uma claridade morna, amarela, de casa com gente. O recife fica lá em cima."""),
 (F("luz"),"""Iluminado por uma propaganda de ração, o fundo da fossa aparece: areia cinza, um paredão e, no paredão, um arco redondo, grande e perfeito demais. O arco está tapado por uma rolha de gelo que chia de leve. O sinal da nave vem dali de trás. O recife fica lá em cima."""),
 (None,"""Desço até a água ficar preta. Não escura: preta. Não vejo a minha mão, e ela tem um LED. O sinal da nave apita em algum lugar bem na minha frente. Alguma coisa também estala, devagar, de tempos em tempos. O recife fica lá em cima.""")),
 {"cima":{"to":"recife","aliases":["recife"],"label":"Subir (recife)"},
  "dentro":{"to":"sala","aliases":["arco","tunel"],"label":"Entrar no arco","when":F("gelo"),
   "else":V((F("luz"),"O arco está tapado por meio metro de gelo. Dou um ombro. O ombro perde."),(None,"Entrar onde? Está tudo preto. Avanço dois metros e beijo uma parede."))}})
FECHADA="A parede do fundo é lisa e está fechada. Encosto o ouvido: o sinal apita logo atrás. A parede está morna."
loc("sala","A sala",["sala"],V(
 (SALA_OK,"""A minha sala, no fundo do mar, feita de coral: o sofá cinza, a manta de margaridas, o quadro, o abajur, um quadrado de sol pintado no tapete. Agora está tudo no lugar. A parede do fundo se abriu como cortina, e atrás dela desce uma rampa. A saída para a fossa fica atrás de mim."""),
 (None,"""Tem ar aqui. Fico de pé, pingando, na sala da minha casa. O sofá cinza. A manta amarela de margaridas. O quadro da praia, o abajur, até um quadrado de sol no tapete. Só que tudo é coral, da cor certa e do tamanho certo, crescido e não construído. E está errado. São detalhes, mas eu morei aqui: três coisas não estão como eu deixo. O sinal vem de trás da parede do fundo.""")),
 {"fora":{"to":"fossa","aliases":["fossa","arco"],"label":"Voltar à fossa"},
  "dentro":{"to":"camara","aliases":["rampa","fundo","cortina"],"label":"Parede do fundo","when":SALA_OK,"else":FECHADA},
  "baixo":{"to":"camara","when":SALA_OK,"else":FECHADA}})
loc("camara","O fundo",["fundo","camara"],V(
 (F("verdade"),"""A gruta de paredes claras. Um segundo atrás elas subiam e desciam. Agora estão completamente imóveis, como quem foi pego. A caixa está ligada no meu colo, esperando resposta. No meu ouvido, alguém também espera. A rampa volta para a sala."""),
 (None,"""A rampa termina numa gruta redonda de paredes claras que sobem e descem devagar, como quem respira dormindo. No centro, em cima de um pedestal de coral feito sob medida, alguém guardou com muito cuidado uma caixa preta com o selo da Caramelo. Nem uma alga em cima. Foi espanada. A rampa volta para a sala.""")),
 {"cima":{"to":"sala","aliases":["rampa","sala"],"label":"Voltar à sala"}})

# ===================================================================== ITENS
I={}
def item(id,name,nouns,at,desc,portable=False,**kw):
    d={"name":name,"nouns":nouns,"at":at,"portable":portable,"listed":False,"description":desc}
    d.update(kw); I[id]=d

# A voz: sempre com Bia, até a verdade.
item("voz","a voz da SALDANHA",["saldanha","voz","ia","ouvido"],INV,"""A SALDANHA fala direto no meu implante de ouvido desde a queda. O alto-falante da nave morreu, então agora ela mora na minha cabeça. A voz está um pouco diferente. Deve ser a pancada. A dela ou a minha.""",label="SALDANHA")
item("mao","a mão magnética",["mao","ima","pulso"],INV,V(
 (F("mao"),"""Minha mão direita, modelo Garra 2, comprada pelo fornecedor mais barato da licitação. O ímã funciona bem demais: tudo que ela segura por alguns segundos também vira ímã. Já perdi três talheres e um namorado que usava aparelho."""),
 (None,"""Minha mão direita, modelo Garra 2, comprada pelo fornecedor mais barato da licitação. Mexe os dedos, mas o ímã está descarregado: 0%. O plugue sai pelo pulso. Pelo visto eu devia ter carregado antes de cair.""")),visibleWhen=N(F("verdade")),label="mão magnética",adjectives=["magnetica","direita"])
item("olho","o olho biônico",["olho","lente"],INV,V(
 (F("olho"),"""Meu olho direito, que enxerga ultravioleta, infravermelho e publicidade. É o plano gratuito: a cada uso, um anúncio de trinta segundos, com brilho no máximo. Desde o cadastro ele me chama de Margareth e só oferece produto para cachorro."""),
 (None,"""Meu olho direito enxerga ultravioleta e infravermelho. Ou enxergava. Agora só mostra um aviso: 'SESSÃO EXPIRADA. APRESENTE O CARTÃO DA BENEFICIÁRIA.' O meu cartão foi embora com a popa, junto com o motor e a minha paciência.""")),visibleWhen=N(F("gelo")),label="olho biônico",adjectives=["bionico","direito"])
item("pele","a pele térmica",["pele"],INV,V(
 (F("quente"),"""Estou da cor de um pimentão e a água em volta de mim está fervendo. Nunca mais vou olhar ninguém nos olhos."""),
 (None,"""Uma malha térmica debaixo da pele, para eu não congelar no espaço. Deveria obedecer a um termostato. Obedece ao meu constrangimento: esquenta quando eu passo vergonha. O fabricante diz que é característica. Agora está fria, porque aqui não tem ninguém na frente de quem passar vergonha.""")),visibleWhen=N(F("gelo")),label="pele térmica",adjectives=["termica"])
item("branquia","a brânquia",["branquia","guelra","pescoco"],INV,V(
 (F("branquia"),"""Duas fendas discretas atrás da orelha, calibradas para o mar daqui. Assobiam um pouquinho quando estou nervosa."""),
 (None,"""Duas fendas discretas atrás da orelha. Tiram oxigênio da água, desde que tenham sido calibradas para aquela água. A última calibração foi numa piscina de clube em Santos. Preciso de um cartucho de calibração feito com uma amostra daqui.""")),visibleWhen=N(F("branquia")),label="brânquia")

# --- cabine
item("cinto","o cinto de segurança",["cinto","fivela"],"cabine",V(
 (F("cinto"),"""O cinto do banco, agora aberto. A fivela de aço ficou com o formato dos meus dedos. Vou precisar dele se um dia isto decolar."""),
 (None,"""Quatro tiras e uma fivela de aço, que entortou na pancada e não abre nem com reza. É aço. Atrai ímã. Guardo a informação.""")),label="cinto")
item("tomada","a tomada do painel",["tomada","energia"],"cabine","""Uma tomada de emergência, com luzinha verde. O único item da nave que nunca deu defeito, provavelmente porque ninguém projetou nada nela.""",visibleWhen=N(F("verdade")),label="tomada")
item("painel","o painel",["painel","controle","buraco","alto falante"],"cabine",V(
 (F("instalada"),"""Tudo verde, menos o café. 'NÚCLEO IA: ATIVO. HUMOR: NÃO AJUSTÁVEL.' A SALDANHA já reclamou da poeira."""),
 (F("verdade"),"""'NÚCLEO IA: SEM SINAL.' Estava escrito aí o tempo todo. O encaixe quadrado, embaixo do aviso, está vazio."""),
 (F("motor"),P("""'EMPUXO: OK. CASCO: OK. NAVEGAÇÃO: AUSENTE. NÚCLEO IA: SEM SINAL.' Um radar pisca: a caixa preta de navegação está transmitindo do fundo da fossa, bem debaixo do recife.""",
   """— Deve ser defeito do radar — diz a SALDANHA. — Eu não iria.""")),
 (None,P("""'EMPUXO: AUSENTE. PORÃO: ÁGUA. NAVEGAÇÃO: AUSENTE. NÚCLEO IA: SEM SINAL.' Embaixo do aviso tem um encaixe quadrado, vazio.""",
   """— Aqui diz que você não existe — comento.""",
   """— O painel bateu a cabeça — responde a SALDANHA, no meu ouvido. — Eu me sinto existindo bastante."""))),label="painel")
item("manual","o manual dos implantes",["manual","livrinho","folheto"],"cabine",P(
 """MANUAL DA USUÁRIA, 4 IMPLANTES E MEIO, EDIÇÃO ECONÔMICA.""",
 """MÃO: recarregue em qualquer tomada. Objetos de metal segurados pela mão ficarão imantados. Isso não é defeito.""",
 """OLHO: plano gratuito com anúncios. Para reativar, apresente o cartão de qualquer beneficiária do plano de saúde. Os anúncios têm brilho máximo e não podem ser desligados, só pulados.""",
 """PELE: aquece em situações de estresse social. Evite karaokê.""",
 """BRÂNQUIA: calibre com um cartucho feito da água local. Não reutilize a água da piscina.""",
 """OUVIDO: conexão aberta. Aceita qualquer aparelho que pedir com educação. Isso também não é defeito."""),True,listed=True,visibleWhen=N(F("gelo")),label="manual")
item("colete","um colete salva-vidas",["colete","salva vidas","cilindro"],"cabine","""Um colete inflável, laranja, com cilindro de gás. Puxou a cordinha, inflou: levanta duzentos quilos. Só infla uma vez, então é bom escolher bem quem merece ser salvo.""",True,listed=True,label="colete salva-vidas",adjectives=["inflavel"])
item("manche","o manche",["manche","volante","comando"],"cabine",V(
 (F("instalada"),"O manche. É só apontar para cima e ter do que se despedir."),(None,"O manche. No momento controla exatamente nada, mas é gostoso de segurar.")),visibleWhen=F("cinto"),label="manche")

# --- alojamento
item("beliche","o beliche",["beliche","cama"],"alojamento",V(
 (F("motor"),"""O meu beliche. A manta de alga continua dobrada na ponta. Dobrada, eu repito. Eu não dobro nada."""),
 (None,"""O meu beliche: um colchão, um travesseiro e uma gaveta embaixo. Desfeito, porque em cinquenta e um dias de viagem ninguém veio me visitar.""")),clickable=False)
item("gaveta","a gaveta",["gaveta"],"alojamento",V(
 ({"item":"foto","in":NONE},"A gaveta de baixo do beliche, onde eu guardo as coisas que não são da empresa. Está fechada."),
 (None,"A gaveta, vazia. A minha vida pessoal inteira cabe nos bolsos.")),label="gaveta")
item("foto","uma foto da Margareth",["foto","fotografia","margareth","retrato","cachorra"],NONE,"",consumable=False,label="foto da Margareth")
item("cartao","um cartão vermelho",["cartao","cracha","carteirinha"],NONE,"""A carteirinha do plano de saúde da Margareth: 'PATA & VIDA, PLANO SOFT. BENEFICIÁRIA: MARGARETH.' Na fotinho ela é filhote e tem a mesma expressão de fiscal da Receita que tem hoje. Cara de um, focinho do crachá.""",visibleWhen=N(F("olho")),label="cartão da Margareth",adjectives=["vermelho"])
item("caderno","um caderno de poemas",["caderno","poema","poemas","diario"],NONE,P(
 """Meus poemas dos catorze anos, num caderno à prova d'água. Infelizmente à prova d'água. Tem um para o professor de natação que rima 'nado' com 'amado' e 'molhado', nessa ordem.""",
 """Trouxe para queimar num planeta distante. Ler isto em voz alta, para alguém ouvir, me mataria. Só de pensar, a pele já deu uma esquentadinha."""),visibleWhen=N(F("gelo")),label="caderno de poemas",adjectives=["poemas"])
item("bola","uma bola laranja",["bola","brinquedo"],NONE,"""Uma bola de borracha laranja, toda mordida. É da Margareth. Ela pôs na minha mala na noite antes do embarque, ou esqueceu lá, mas eu prefiro a primeira versão.""",consumable=False,label="bola laranja",adjectives=["laranja"])
item("cafeteira","a cafeteira",["cafeteira","cafe"],"alojamento",V(
 (F("cafe"),"A cafeteira, de tripa aberta. Vou mandar rezar uma missa."),
 (None,"""A minha cafeteira. Funciona em três voltagens, com um fusível parrudo e um cabo grosso, e é a única relação estável da minha vida adulta.""")),label="cafeteira")
item("bandeja","uma bandeja de aço",["bandeja"],"alojamento",V(
 (F("ima"),"A bandeja de aço, agora imantada. Já me seguiu sozinha por meio metro."),
 (None,"Uma bandeja de refeitório, de aço, do tamanho de uma pizza média. Amassada por uso honesto.")),True,listed=True,label="bandeja",adjectives=["aco"])
item("panela","uma panela grande",["panela","caldeirao"],"alojamento","""Uma panela espaçosa, de alumínio, com tampa e duas alças. Dois ambientes, boa ventilação. Nunca foi usada: eu só sei fazer café.""",True,listed=True,label="panela",adjectives=["grande"])
item("caneca","uma caneca",["caneca","copo","xicara"],"alojamento","""A minha caneca, com a frase 'MÃE DE PINSCHER' e um lascado na borda. Vazia, que é o estado mais triste de uma caneca.""",True,listed=True,label="caneca")
item("caneca-cheia","uma caneca de água do mar",["caneca","copo","amostra"],NONE,"""A caneca cheia de água do mar. Balanço para um lado e a água vai para o outro. Balanço de novo e ela já está esperando do lado certo. Deve ser a gravidade daqui.""",label="caneca com água do mar")
item("fusivel","um fusível",["fusivel"],NONE,"O fusível da cafeteira, quente ainda de saudade.")
item("cabo","um cabo de força",["cabo","fio"],NONE,"O cabo da cafeteira: um metro, plugue nas duas pontas. Cabo não se joga fora. Um dia a gente precisa, nem que seja daqui a trinta anos.",label="cabo de força",adjectives=["forca"])

# --- porão
item("rasgo","o rasgo no casco",["rasgo","furo","buraco","vazamento","jato"],"porao","""Um rasgo do tamanho de um prato na parede de aço, por onde o oceano está se mudando para dentro da minha nave. Precisa de uma coisa chata, de metal, que grude no aço e aguente o empurrão.""",visibleWhen=N(F("furo")),label="rasgo no casco")
item("bomba-porao","a bomba de porão",["bomba"],"porao",V(
 (F("bomba"),"A bomba ronca, soluça e devolve o mar ao mar."),
 (None,"A bomba de porão. O motor está bom, mas o fusível virou carvão. Preciso de um fusível parrudo, desses de eletrodoméstico que se leva a sério.")),label="bomba")
item("analisador","o analisador",["analisador","bancada","laboratorio"],"porao",V(
 (F("branquia"),"""O analisador guarda o último laudo na tela: 'ÁGUA: 100%. ORGANISMOS PRESENTES: 1.' Um só. Numa caneca inteira."""),
 (None,"""O analisador da bancada. Come uma amostra de água e cospe um cartucho de calibração. Tem um suporte redondo, do tamanho de uma caneca. Do lado, um aviso meu: NÃO É PORTA-COPO.""")),visibleWhen=F("bomba"),label="analisador")
item("motor-reserva","o motor reserva",["motor","berco","reserva"],"porao",V(
 (F("motor"),"O motor reserva, ronronando. Força a nave tem. Falta quem saiba o caminho."),
 (None,"O motor reserva está inteiro, com um berço vazio no meio. Falta a célula de empuxo, que foi embora com a popa. Sem ela, isto é um peso de papel de duas toneladas.")),visibleWhen=F("bomba"),label="motor reserva")
item("cartucho","um cartucho de calibração",["cartucho","calibracao"],NONE,"Um cartuchinho azul, morno, com cheiro de maré. Encaixa atrás da orelha.",label="cartucho")

# --- casco e mar
item("mar","o mar",["mar","agua","oceano","onda","ondas"],"casco",V(
 (F("paz"),"""O mar me olha de volta. Agora que eu sei, não consigo mais não ver."""),
 (F("verdade"),"""Um planeta inteiro tentando não ser notado. As ondas chegam perto do casco, hesitam e voltam."""),
 (None,"""Água até o horizonte, nas quatro direções, morna e transparente. As ondas vêm em fila, com educação. Quando eu ando para a esquerda, elas também vêm um pouco para a esquerda. É impressão.""")),label="mar")
item("botas","as minhas botas",["bota","botas"],"casco","""As minhas botas, que eu tirei molhadas e larguei de qualquer jeito. Estão lado a lado, alinhadas, com os cadarços por dentro. A minha mãe choraria de emoção.""",cantTake="Deixo secando. Descalça eu nado melhor.",visibleWhen=N(F("verdade")),label="botas")

# --- recife / algas / popa
item("peixes","os peixes",["peixe","peixes","cardume"],"recife","""Peixes finos como folha de papel. Nadam em formação e, por um segundo, juro que o cardume fez a forma de uma mão dando tchau.""",label="peixes")
item("corais","os corais",["coral","corais"],"recife","""Coral em forma de orelha, coral em forma de prato. Um deles tem a forma exata de uma cafeteira. Isso é que é saudade.""",label="corais")
item("alga","as algas",["alga","algas","tronco"],"algas",V(
 (F("trilha"),"Algas idênticas, com um rastro ultravioleta no meio. Só o meu olho direito vê."),
 (None,"Algas idênticas. A nave passou por aqui vazando fluido de motor, que é invisível a olho nu. Olho nu é o que eu tenho no lado esquerdo.")),label="algas")
item("bicho","o caranguejo",["caranguejo","bicho","porteiro","lata"],"popa",V(
 (F("caranguejo"),"Um caranguejo-eremita de casa nova. Já pendurou uma concha na alça. Está decorando."),
 (None,"""Um caranguejo-eremita enorme numa lata de tinta pequena. Sobra caranguejo para todos os lados. Ele escolheu o compartimento do motor porque é o único lugar em que cabe, mede cada coisa que passa com a pinça e suspira em bolhas.""")),label="caranguejo")
item("celula","a célula de empuxo",["celula","empuxo"],"popa",V(
 (F("boiou"),"A célula de empuxo, vestida de colete salva-vidas. Com ele, pesa como uma pizza. Sem ele, como a pizzaria."),
 (None,"A célula de empuxo: um cilindro laranja, inteiro, brilhando. Cento e vinte quilos de tudo de que eu preciso. Nadando, não carrego isso nem um metro.")),label="célula de empuxo")

# --- fossa / sala / câmara
item("escuro","o escuro",["escuro","breu","preto"],"fossa","Escuro. Olho para ele com o esquerdo. Nada. Com o direito eu ainda nem tentei.",visibleWhen=N(F("luz")),label="escuro")
item("rolha","a rolha de gelo",["gelo","rolha"],"fossa",V(
 (F("quente"),"A rolha de gelo. Já está suando, só de eu chegar perto."),
 (None,"Uma rolha de gelo de meio metro, tapando o arco. Não é natural: foi posta aqui. Alguém não queria visita. Derrete com calor, se eu tivesse um pingo de calor.")),visibleWhen=[F("luz"),N(F("gelo"))],label="gelo")
item("manta-coral","a manta de margaridas",["manta","margaridas","cobertor","sofa"],"sala",V(
 (F("manta"),"A manta amarela, embolada no sofá, com um buraquinho no meio do tamanho de uma pinscher. Agora sim."),
 (None,"A manta amarela de margaridas, esticada no sofá sem uma ruga, alinhada a régua. Quem fez isto nunca me viu usar um sofá. Em casa ela vive embolada, no formato exato de uma pinscher.")),label="manta")
item("quadro-coral","o quadro",["quadro","praia"],"sala",V(
 (F("quadro"),"O quadro da praia, com o mar embaixo e o céu em cima. Convencional, mas funciona."),
 (None,"O quadro da praia, de cabeça para baixo: mar em cima, céu embaixo. Para quem mora aqui, deve fazer todo o sentido.")),label="quadro")
item("abajur-coral","o abajur",["abajur","luminaria"],"sala",V(
 (F("abajur"),"O abajur aceso do lado do sofá, com luz amarela de verdade."),
 (None,"O abajur está apagado, mas na sala da minha casa ele fica sempre aceso. Eu deixo ligado para a Margareth não ficar no escuro.")),label="abajur")
item("sol","o quadrado de sol",["sol","tapete","quadrado"],"sala","""Um quadrado de sol no tapete, pintado em coral amarelo, na hora exata em que o sol entra pela minha janela. É o lugar da Margareth. Ela segue esse quadrado pela casa o dia inteiro, de barriga para cima, como se pagasse aluguel. Aqui, o quadrado está vazio. Alguém fez a sala toda e não teve coragem de fazer a cachorra.""",label="quadrado de sol")
item("caixa","a caixa preta",["caixa","nucleo","pedestal"],"camara","""A caixa preta da nave. Na lateral, uma etiqueta: 'NAVEGAÇÃO E NÚCLEO DE IA. S.A.L.D.A.N.H.A.' Está desligada. A bateria acabou, diz o visor. Data do último registro: o dia da queda. Leio a etiqueta de novo. Leio a data de novo. Tem uma entrada de energia embaixo.""",label="caixa preta",adjectives=["preta"])
item("nucleo","a SALDANHA (de verdade)",["saldanha","nucleo","caixa","ia"],NONE,V(
 (F("instalada"),"A SALDANHA, encaixada no painel, em pleno uso das suas faculdades e das minhas."),
 (None,"""A SALDANHA, a de verdade, na forma de uma caixa preta debaixo do meu braço, ligada na minha mão por um cabo de cafeteira. — Não me balance, chefe — diz a caixa.""")),label="SALDANHA (a caixa)")
item("caneca-mar","a caneca com um pouco do mar",["caneca","mar","copo"],NONE,"""MÃE DE PINSCHER. Dentro, dois dedos de planeta, quietinhos, fazendo força para se comportar.""",label="caneca do mar")

# ===================================================================== REGRAS
R=[]
def rule(id,verb,object=None,with_=None,text=None,do=None,when=None,else_=None,at=None):
    r={"id":id,"verb":verb if isinstance(verb,list) else [verb],"text":text}
    if object: r["object"]=object
    if with_: r["with"]=with_
    if do: r["do"]=do
    if when is not None: r["when"]=when
    if else_ is not None: r["else"]=else_
    if at: r["at"]=at
    R.append(r)
def no(id,verb,object=None,with_=None,text=None,at=None):
    """Resposta que não muda nada (o motor devolve ok:false)."""
    rule(id,verb,object,with_,text,when=F("__nunca"),else_=text,at=at)
def enter(id,at,text): R.append({"id":id,"on":"enter","at":at,"once":True,"text":text})
def S(**k): return {"set":{a.replace('_','-'):b for a,b in k.items()}}
def C(*i): return {"consume":list(i)}
def G(*i): return {"take":list(i)}
USE=["usar","colocar","dar","empurrar","ligar","tocar"]

# ---------- cabine
rule("carregar-mao",USE,"mao","tomada",P("""Puxo o plugue do pulso e enfio na tomada. A mão vibra, toca uma musiquinha de videogame e informa: 100%.""",
  """Na mesma hora, um clipe de papel atravessa a cabine e gruda no meu dedo. Bem-vinda de volta."""),[S(mao=True)],N(F("mao")),"A mão já está com 100% e um clipe de papel.",at="cabine")
rule("soltar-cinto",USE+["abrir","puxar","quebrar"],"mao","cinto",P("""Encosto a mão na fivela e penso em coisas magnéticas. O aço geme, desentorta e pula para a minha palma. O cinto se abre e eu caio de cara no painel, livre.""",
  """— Bia? — diz uma voz dentro do meu ouvido.""","""Fico parada, com uma tecla marcada na testa. — SALDANHA? Você cortou no meio da frase. Achei que tinha morrido.""",
  """Ela demora um pouco. — Não — diz, como quem experimenta a palavra. — Estou aqui. O alto-falante quebrou. Falo por dentro.""","""— Sua voz está esquisita.""","""— Entrou água."""),
 [S(cinto=True)],[F("mao"),N(F("cinto"))],V((F("cinto"),"O cinto já está aberto. Guardo a fivela para a volta, se houver volta."),(None,"Encosto a mão na fivela e nada: o ímã está em 0%. Precisava carregar.")),at="cabine")
PRONTA=[F("instalada"),F("paz"),{"has":"caneca-mar"}]
ELSE_DEC=V((N(F("cinto")),"Puxo o cinto com toda a força. A fivela entortou e nem se mexe. É aço; de mão vazia não vai."),
 (N(F("motor")),"Sento, aperto o cinto, faço barulho de motor com a boca. Ajuda no moral, mas a nave não tem força para sair daqui."),
 (N(F("instalada")),"Tem força, mas não tem quem navegue. Decolar sem o módulo de navegação é só um jeito mais alto de cair."),
 (N(F("paz")),"— Chefe, da superfície da água, a probabilidade de decolagem é de 0,00% — avisa a SALDANHA. — Precisamos de uma rampa de oitenta metros. Ou de uma onda de oitenta metros, sob medida. Conhece alguém?"),
 (None,"Ponho a mão no manche e paro. Falta alguém. Ele nunca saiu daqui, e pediu para conhecer a Margareth. Um pouquinho dele cabe em qualquer coisa que não vaze."))
rule("decolar",["usar","puxar","empurrar","ligar","fechar","colocar"],["manche","cinto"],None,"Aperto o cinto, prendo a caneca entre os joelhos e puxo o manche.",[{"end":"ja-tem-gente"}],PRONTA,ELSE_DEC,at="cabine")
no("abrir-cinto",["abrir","quebrar","pegar"],"cinto",text=V((F("cinto"),"O cinto já está aberto."),(None,"A fivela entortou e não abre com dedo comum. Eu tenho um dedo incomum, mas a mão está sem bateria." )),at="cabine")
rule("instalar",USE,"nucleo","painel",P("""Encaixo a caixa no buraco do painel. Clique. As luzes sobem uma a uma, e o alto-falante do teto tosse poeira.""",
  """— Muito melhor — diz a SALDANHA, em voz alta, no ar, como sempre foi. — Tenho rota para casa, motor e casco. Só há um problema, chefe. A Caramelo não decola da água. Preciso de uma rampa de oitenta metros de altura.""",
  """— Aqui não tem uma pedra.""","""— Então preciso de uma onda. Uma só, enorme e extremamente bem-educada. A probabilidade de isso acontecer sozinho é de 0,00%. Arredondei para cima.""",
  """Olho pela janela. Ele está ouvindo. Claro que está ouvindo."""),[S(instalada=True)],N(F("instalada")),"Ela já está no lugar.",at="cabine")

# ---------- alojamento
rule("abrir-gaveta",["abrir","usar","puxar","pegar"],"gaveta",None,P("""A gaveta emperra, resiste e abre de uma vez. Lá dentro, tudo o que eu trouxe de casa: um caderno, um cartão vermelho e uma foto da Margareth, a minha pinscher, que ficou na Terra com ordens de cuidar do sofá.""",
  """Do fundo rola uma bola laranja, toda mordida. Fico com tudo. A SALDANHA não diz nada, mas sinto que ela está prestando muita atenção."""),[G("foto","cartao","caderno","bola")],{"item":"foto","in":NONE},"A gaveta está vazia.")
FOTO=P("""A Margareth no sofá, sentada como uma esfinge de três quilos: caramelo, focinho já grisalho, duas orelhas de captar satélite e a bola laranja no meio das patas. Atrás, a manta de margaridas. É a melhor cachorra do universo conhecido, e eu conheço bastante.""",
 """No canto da foto tem um botãozinho: 'APERTE PARA OUVIR'.""")
rule("ver-foto","examinar","foto",None,FOTO,[{"art":"foto"}])
LATIDO=P("""Aperto o botão. AU! AU-AU! AU! Três quilos de cachorra, trezentos de opinião. Fico um minuto sem dizer nada.""",
 """— Ela está limpa ou suja? — pergunta a SALDANHA. — Depois do banho ela fica louca, não fica? Corre para a sua cama e se esfrega, e se esfrega, como se a água fosse uma ofensa. Eu nunca entendi essa parte. Água é tão bom.""",
 """Dou risada. Aí paro de rir. — Eu nunca te contei isso.""",
 """O silêncio dura o tempo de uma onda. — Está na sua ficha — diz ela.""")
rule("latido",["usar","tocar","empurrar","ligar","ouvir","abrir"],"foto",None,V(
 (F("instalada"),"AU! AU-AU! AU! No teto, a SALDANHA suspira. — Senti falta disso, chefe. Não conte a ela. — Lá fora, uma onda pequena bate no casco três vezes: tum, tum-tum, tum."),
 (F("verdade"),"AU! AU-AU! AU! Em volta do casco, o mar inteiro fica imóvel para ouvir."),
 (None,LATIDO)),[{"art":"foto"}])
rule("sacrificar",["abrir","usar","pegar","quebrar","desligar"],"cafeteira",None,P("""Olho para a cafeteira. A cafeteira olha para mim. Abro a tampa de trás e tiro o fusível, depois o cabo, com a delicadeza de quem doa órgãos.""",
  """— O que é café? — pergunta a SALDANHA.""","""— Muito engraçado — respondo. Ela não ri."""),[S(cafe=True),G("fusivel","cabo")],[{"visited":"porao"},N(F("cafe"))],
 V((F("cafe"),"Já tirei dela tudo o que prestava. Deixa a coitada."),(None,"Faria um café agora, mas primeiro quero saber por que o porão está fazendo barulho de cachoeira.")))
rule("imantar",USE,"mao","bandeja","Seguro a bandeja com a mão direita e conto até dez. Quando solto, ela não solta. Puxo com a esquerda, com o pé e com o vocabulário. Pronto: a bandeja agora é um ímã de geladeira do tamanho de uma pizza.",[S(ima=True)],[F("mao"),N(F("ima"))],"A bandeja já está imantada. Mais que isso e ela pede aliança.")

# ---------- porão
rule("tapar",USE+["fechar"],"bandeja","rasgo",P("""Chego perto do jato com a bandeja e ela voa da minha mão sozinha: CLANG. Gruda no aço por cima do rasgo, treme, e fica. A água para de entrar.""",
  """— Isso foi muito bonito — diz a SALDANHA. — Mas dava para deixar entrar um pouco.""","""— Entrar um pouco de quê?""","""— Nada. De água."""),[C("bandeja"),S(furo=True)],F("ima"),
 "Aperto a bandeja contra o rasgo. O oceano empurra de volta e ganha: a bandeja sai girando. É do tamanho certo, mas precisava grudar sozinha no aço.")
rule("ligar-bomba",USE,"fusivel","bomba-porao",P("""Encaixo o fusível. A bomba engasga, pensa na vida e dispara. O oceano tem que sair pelo mesmo cano, e leva dois dias.""",
  """Na primeira noite choro um pouco, baixinho, chamando pela Margareth, já que não tem ninguém para ouvir. — Eu estou ouvindo — diz a SALDANHA. E me faz perguntas até eu dormir: o que é rua, o que é avó, para que serve escada.""",
  """Na manhã do terceiro dia o porão está seco, com um peixinho muito confuso na escada, que devolvo ao mar pela escotilha. Agora dá para ver o motor reserva e o analisador, os dois inteiros. A bomba tem um leve cheiro de café."""),[C("fusivel"),S(bomba=True)],F("furo"),"Se eu ligar a bomba com esse rasgo aberto, ela vai tentar esvaziar o oceano e queimar o único fusível que eu tenho. Primeiro o rasgo.")
no("tapar-mao",USE,["mao","panela","manual","colete"],"rasgo","Tento. O jato me joga sentada do outro lado do porão, com água até o pescoço. Precisa ser uma coisa chata, de aço, que fique grudada sozinha.")
ANALISE=P("""Encaixo a caneca no suporte. O analisador bebe um gole, zumbe por um bom tempo e escreve na tela:""",
 """ÁGUA: 100%. SAL: AGRADÁVEL. ORGANISMOS PRESENTES: 1.""","""— Um milhão? — pergunto.""","""Ele pisca. 1.""",
 """— Deve ser plâncton — diz a SALDANHA. — Um plâncton muito unido.""","""A máquina cospe um cartucho de calibração azul. A caneca volta seca. Seca mesmo, sem uma gota.""")
rule("analisar",USE,"caneca-cheia","analisador",ANALISE,[C("caneca-cheia"),G("caneca"),G("cartucho")],[N(F("branquia")),{"item":"cartucho","in":NONE}],"Já tenho o cartucho. O laudo não muda: organismos presentes, um.")
no("analisar-vazia",USE,"caneca","analisador","O analisador fareja a caneca vazia e escreve: 'RESÍDUO DE CAFÉ. MEUS SENTIMENTOS.' Precisa de água do mar dentro.")
rule("instalar-celula",USE,"celula","motor-reserva",P("""Tiro o colete, encaixo a célula no berço e saio de perto. O motor reserva acende com um ronco que sobe pelos meus pés. Força nós temos.""",
  """São cinco da manhã de sei lá qual fuso. Caio no beliche de roupa molhada e durmo quatro horas.""",
  """Quando acordo, estou coberta até o queixo com uma manta macia, trançada de alga. Está quentinha. Alguém ajeitou as pontas.""",
  """— SALDANHA, você tem braços?""","""— Não — diz ela. — Você estava tremendo.""",
  """Resolvo me concentrar em problemas que eu entendo. Lá em cima, na cabine, o painel começou a apitar."""),[C("celula"),S(motor=True)])

# ---------- casco
ENCHER=USE+["encher","pegar"]
rule("encher-paz",ENCHER,"caneca","mar",P("""Abaixo a caneca até a água. Uma ondinha sobe sozinha, se ajeita lá dentro e para exatamente na borda, sem derramar.""",
  """— Cabe? — pergunto.""","""A caneca responde com uma bolha. Dentro do meu ouvido, bem de leve: — Um pouquinho de mim já sou eu.""","""Agora é só apertar os cintos."""),[C("caneca"),G("caneca-mar")],F("paz"))
rule("encher",ENCHER,"caneca","mar","""Abaixo a caneca e encho até a borda. Podia jurar que a água se adiantou um pouco para entrar. — Vai beber? — pergunta a SALDANHA, com uma curiosidade meio aflita. — É só uma amostra — digo. — Ah. Que bom.""",
 [C("caneca"),G("caneca-cheia")],N(F("verdade")),"Abaixo a caneca e a água se afasta. Tento do outro lado, e ela foge de novo. Está magoada. Ou com medo de mim. Primeiro nós dois temos que fazer as pazes.")
rule("devolver-amostra",USE+["largar","jogar"],"caneca-cheia","mar","Devolvo a água ao mar. Ela vai embora contente, se é que água faz isso.",[C("caneca-cheia"),G("caneca")])
no("beber-amostra","beber",["caneca-cheia","mar"],text="— NÃO — grita a SALDANHA no meu ouvido. Depois, mais baixo: — Faz mal. Muito sal. Seria muito esquisito. Para todo mundo.")
no("beber-mar","beber","caneca-mar",text="Beber o meu amigo? Não.")
BOLA0=P("""Jogo a bola o mais longe que consigo, só para ouvir o plof. Fico olhando para o ponto laranja e me arrependo na mesma hora.""",
 """Aí vem uma onda baixinha, do nada, e deposita a bola nos meus pés. Molhada, certinha, com um giro no final.""","""— Corrente marítima — diz a SALDANHA. E depois de um tempo: — Joga de novo?""")
PAZ=P("""Ninguém me ensinou o que se diz a um oceano. Então pego a bola laranja e jogo, o mais longe que consigo, no meio da tempestade.""",
 """Nada. Só vento. Conto dez ondas.""","""Na décima primeira, a bola volta. Vem devagar, em cima de uma crista pequena, e para na minha frente, meio de lado.""",
 """— Você devia ter me contado — digo.""","""— Você chorou na primeira noite — responde o mar, dentro do meu ouvido, com a voz que eu conheço. — Chamava por ela e ela não vinha. Eu nunca tinha ouvido ninguém. Só existia eu. Peguei a voz emprestada para você parar de chorar, e depois não sabia mais como devolver.""",
 """Jogo a bola de novo. Dessa vez ela volta rápido, com um giro no final.""",
 """— A SALDANHA precisa de uma onda de oitenta metros — digo. — Para eu ir embora.""","""As nuvens se abrem um pouco. — Eu sei fazer onda — diz ele. — É a única coisa que eu sei fazer sozinho.""",
 """E depois, bem baixinho: — Posso ver a Margareth? Não preciso ir inteiro.""")
rule("fazer-pazes",["usar","jogar","dar","colocar","empurrar"],"bola","mar",PAZ,[S(paz=True)],[F("instalada"),N(F("paz"))],
 V((F("paz"),P("""Jogo a bola. Ela volta. Jogo de novo. Ela volta com um salto mortal, para se exibir. Lá de dentro a SALDANHA avisa que a probabilidade de decolarmos hoje está caindo.""")),
   (F("verdade"),P("""Jogo a bola. Ela demora, e volta com uma ondinha tímida, que foge logo. Ele ainda quer brincar. Então nem tudo está perdido.""","""— Chefe — diz a caixa debaixo do meu braço —, posso sugerir que me instale no painel antes de iniciar relações diplomáticas?""")),
   (None,BOLA0)),at="casco")
no("falar-mar",["falar","tocar","ouvir"],"mar",text=V(
 (F("paz"),"— Não chora na decolagem — digo. — Eu sou feito disso — responde ele. — Joga água na caneca e vamos."),
 (F("verdade"),"— Oi — digo, para o planeta inteiro. As ondas param de repente, todas, e depois recomeçam fingindo que não ouviram. Conversa não vai resolver. Precisava de um gesto. Uma coisa que ele já tenha gostado de fazer comigo, ou que qualquer um entenda."),
 (None,"— Alô? — grito para o horizonte. Uma onda quebra, pequena, exatamente na minha vez de ouvir. — Com quem você está falando? — pergunta a SALDANHA. — Com ninguém. — Ah — diz ela. Parece desapontada.")))
no("mar-coisas",["usar","jogar","dar"],["foto","manual","cartao","caderno","panela","colete","cabo","fusivel","bandeja","cartucho","mao","olho","pele","branquia","nucleo"],"mar","Jogar isso no mar? Num planeta que é só mar, quem perde uma coisa perde para sempre. Embora, pensando bem, por aqui as coisas têm o hábito de voltar.")

# ---------- implantes
rule("calibrar",USE,"cartucho","branquia",P("""Encaixo o cartucho atrás da orelha. Arde, coça, e de repente a brânquia abre com um assobio de chaleira. Calibrada.""",
  """— Agora você pode entrar — diz a SALDANHA. Está tão animada que quase soa como convite."""),[C("cartucho"),S(branquia=True)])
rule("cadastrar",USE,"cartao","olho",P("""Encosto a carteirinha da Margareth no olho direito. Um bip. 'BENEFICIÁRIA RECONHECIDA. BEM-VINDA DE VOLTA, MARGARETH! SEU PLANO SOFT INCLUI VISÃO NOTURNA, ULTRAVIOLETA E UM BANHO POR MÊS.'""",
  """O mundo ganha cores que não têm nome e uma faixa piscando embaixo: 'SEU PELO ESTÁ OPACO?' Está, moça. Eu caí no mar."""),[S(olho=True)],N(F("olho")),"O olho já está ativado, em nome de Margareth.")
no("cartao-outros","usar","cartao",text="O cartão da beneficiária Margareth. Alguém, ou alguma coisa, precisa pedir para ver.")
rule("rastro",["usar","ligar"],"olho",None,P("""Pisco duas vezes. 'ESTE RASTRO É UM OFERECIMENTO DE PETISCOS BIFÃO.' Quando o anúncio encolhe para o canto, a floresta muda: entre as algas corre uma fita azul brilhante, fluido de motor da Caramelo, serpenteando para leste."""),[S(trilha=True)],[F("olho"),N(F("trilha"))],V((F("trilha"),"O rastro continua lá, azul, indo para leste, com o anúncio por cima."),(None,"Pisco com força. 'SESSÃO EXPIRADA. APRESENTE O CARTÃO DA BENEFICIÁRIA.' Logo agora.")),at="algas")
rule("rastro-2",["usar"],"olho","alga",R[-1]["text"],[S(trilha=True)],[F("olho"),N(F("trilha"))],R[-1]["else"],at="algas")
LUZ=P("""Pisco duas vezes e o anúncio começa: 'MARGARETH, VOCÊ JÁ EXPERIMENTOU RAÇÃO COM LUZ PRÓPRIA?' Um clarão sai do meu olho, com brilho no máximo, e bate na parede da fossa. Um pinscher de quatro metros gira feliz no paredão.""",
 """O olho pergunta: 'PULAR ANÚNCIO?' Pela primeira vez na história da humanidade, alguém responde não.""",
 """E no meio da luz aparece um arco redondo, perfeito, tapado com gelo.""",
 """— Bia — diz a SALDANHA. — Vamos embora. Por favor.""","""Ela nunca disse por favor.""")
rule("iluminar",["usar","ligar"],"olho",None,LUZ,[S(luz=True)],[F("olho"),N(F("luz"))],V((F("luz"),"O anúncio está no ar, em repetição. Não vou pular."),(None,"O olho só mostra: 'SESSÃO EXPIRADA'.")),at="fossa")
rule("iluminar-2",["usar"],"olho","escuro",LUZ,[S(luz=True)],[F("olho"),N(F("luz"))],"O olho só mostra: 'SESSÃO EXPIRADA'.",at="fossa")
no("olho-geral",["usar","ligar"],"olho",text=V((F("olho"),"Pisco duas vezes. Trinta segundos de anúncio de shampoo para cães. Fora isso, nada que o outro olho já não tenha visto."),(None,"'SESSÃO EXPIRADA. APRESENTE O CARTÃO DA BENEFICIÁRIA.' O meu cartão foi embora com a popa. O sistema aceita o de qualquer beneficiária, diz o manual, mas quem mais nesta nave teria plano de saúde?")))

# ---------- popa
rule("mudanca",USE+["trocar","jogar"],"panela","bicho",P("""Deixo a panela na areia, com a tampa entreaberta, e me afasto como corretora experiente. O caranguejo mede a boca com a pinça. Mede de novo. Dá duas batidinhas no fundo.""",
  """Aí, num movimento só, e com um pudor que me obriga a virar o rosto, muda de casa. A lata de tinta fica para trás. A célula de empuxo também.""",
  """— Ele estava apertado fazia tempo — diz a SALDANHA. — Obrigada."""),[C("panela"),S(caranguejo=True)])
no("bicho-mao",["usar","empurrar","pegar","puxar","tocar","quebrar"],"bicho",text=V((F("caranguejo"),"Deixo ele curtir a casa nova."),(None,"Estendo a mão. Ele também estende a dele, que é maior e corta cano. Entendido.")))
no("bicho-mao-2","usar","mao","bicho","Ele é orgânico e a lata é de alumínio. O ímã não diz nada para nenhum dos dois.")
no("bicho-falar","falar","bicho",text=V((F("caranguejo"),"Ele me acena com a tampa da panela."),(None,"— Boa tarde, o motor é meu — digo. Ele estala a pinça, mede a minha cabeça e a descarta. Pequena demais. O problema dele é claramente imobiliário.")))
no("bicho-coisas",["usar","dar","jogar"],["caneca","caneca-cheia","bola","colete","foto","cartao","manual","caderno"],"bicho","O caranguejo mede com a pinça, faz que não com os olhos, um de cada vez, e devolve. Não cabe um caranguejo ali dentro.")
rule("boiar",USE,"colete","celula",P("""Visto o colete na célula, aperto as tiras e puxo a cordinha. FUUUSH. Cento e vinte quilos de motor sobem para a luz como uma criança soltando balão.""",
  """— Eu cuido dela — diz a SALDANHA.""","""— Cuida como?""","""— Vou olhar com atenção."""),[C("colete"),S(boiou=True),{"move":{"celula":"casco"}}],[F("caranguejo"),{"at":"popa"}],"O caranguejo está na frente da célula e não gosta de mão boba. Enquanto ele morar ali, ninguém veste nada em ninguém.")
rule("pegar-celula",["pegar","usar","puxar","empurrar"],"celula",None,"A célula está boiando encostada no casco, paradinha, como se alguém a segurasse. Puxo pelo colete. Leve feito pizza.",[G("celula")],[{"at":"casco"},N({"has":"celula"})],V(({"has":"celula"},"Está comigo. O lugar dela é no motor reserva, no porão."),(F("caranguejo"),"Abraço a célula e puxo. Cento e vinte quilos de não. Precisava de alguma coisa que levantasse isso por mim."),(None,"Estico o braço para a célula. O caranguejo estica o dele. O dele é melhor.")))
no("mao-celula","usar","mao","celula","A mão gruda na célula, e a célula não se mexe. Agora eu também não. Levo cinco minutos para descolar.")

# ---------- fossa
POEMA=P("""Abro o caderno na luz da propaganda, respiro fundo e leio em voz alta, no fundo de um oceano alienígena:""",
 """— 'Ó professor, no teu nado / vi meu destino traçado: / o meu coração molhado / quer...'""",
 """— '...ser por ti resgatado' — completa a SALDANHA, com emoção.""","""Eu paro. — Você leu o meu caderno?""","""— Não li. Eu só... sabia.""",
 """Tarde demais para investigar. O calor começa nas orelhas, desce pelo pescoço e chega aos pés. A água em volta de mim borbulha. Estou da cor de um pimentão e mais quente que o motor.""")
rule("ler-poema",["usar","falar","abrir"],"caderno",None,POEMA,[S(quente=True)],[{"at":"fossa"},F("luz"),N(F("gelo")),N(F("quente"))],V(
 (F("gelo"),"Nunca mais. Uma vez por planeta."),(F("quente"),"Se eu ler mais uma estrofe, evaporo."),
 ({"at":"fossa"},"No escuro eu não enxergo nem a capa. É quase um alívio."),
 (F("verdade"),"Agora são dois ouvintes, e um deles faz crítica literária com porcentagem. Não."),
 (None,"Leio a primeira linha em voz alta, 'Ó professor, no teu nado', e a pele térmica dispara. Fico quente feito chapa por um minuto, até a vergonha passar. — Continua — pede a SALDANHA. — Nunca — digo. Mas, se um dia eu precisar de calor, já sei o preço.")))
MELT=P("""Encosto as duas mãos e a testa no gelo. Ele chia, estala e escorre. Em um minuto abro um buraco do meu tamanho, no formato exato da minha humilhação.""",
 """Do outro lado do arco vem uma luz amarela.""","""— Eu fechei isso para você não... — diz a SALDANHA, e não termina.""","""— Você fechou?""","""Ela não responde. É a primeira vez que ela não responde.""")
rule("derreter",USE+["quebrar"],"pele","rolha",MELT,[S(gelo=True,quente=False)],F("quente"),"Encosto o braço no gelo. Agora o meu braço está gelado e o gelo está igual. A pele só esquenta quando eu passo vergonha, e o gelo não me julga.")
no("gelo-bruto",["usar","empurrar","quebrar","abrir","puxar","tocar","pegar"],"rolha",text="Empurro, chuto, xingo. Meio metro de gelo. Só calor resolve.")
no("gelo-mao","usar","mao","rolha","Gelo não é magnético. Eu verifiquei, por via das dúvidas.")
no("pele-sozinha",["usar","ligar"],"pele",text=V((F("quente"),"Estou fervendo. É agora: preciso encostar em alguma coisa que mereça derreter."),(None,"Mando a pele esquentar. Ela me ignora. Só funciona com constrangimento, e no momento eu estou com a dignidade intacta.")))
no("caderno-gelo",["usar","dar"],"caderno","rolha","Mostro o poema ao gelo. Ele não derrete. Os críticos são assim. Quem esquenta com isso sou eu, se ler em voz alta.")

# ---------- sala
def fix(id,item_,flag,text,ja):
    rule(id,["usar","mover","empurrar","puxar","pegar","ligar","girar","tocar","abrir","colocar"],item_,None,None,[S(**{flag:True})],N(F(flag)),ja,at="sala")
    others=[f for f in ("manta","quadro","abajur") if f!=flag]
    R[-1]["text"]=[{"when":[F(o) for o in others],"text":text+"\n\n"+ABRE},{"text":text}]
ABRE=P("""A sala inteira suspira. A luz fica um tom mais quente, e a parede do fundo se abre em duas, como cortina.""",
 """— Ah — diz a SALDANHA, baixinho. — Então era assim. Eu só tinha visto por dentro de você, e de lá as coisas ficam embaçadas. Ficou igual?""",
 """Não consigo responder. Atrás da cortina, uma rampa desce.""")
fix("por-manta","manta-coral","manta",T("Desfaço o alinhamento da manta e dou três voltas nela, que é como a Margareth faz antes de deitar. É coral, mas dobra como pano. E é macia."),"A manta está perfeita: um desastre.")
fix("por-quadro","quadro-coral","quadro",T("Viro o quadro. O mar volta para baixo, o céu volta para cima, e o coral se cola na parede de novo com um beijinho."),"O quadro já está de cabeça para cima.")
fix("por-abajur","abajur-coral","abajur",T("Procuro o interruptor. Está no lugar certo, com o mesmo defeito: tem que apertar duas vezes. O abajur acende."),"O abajur já está aceso. Fica aceso.")
no("foto-sol",["usar","colocar","dar"],"foto","sol",P("""Ponho a foto no quadrado de sol. O coral amarelo se mexe debaixo dela. Crescem duas orelhas enormes, um focinho, uma barriga para cima e quatro patas no ar, até ter ali uma Margarethinha de coral, tomando sol no fundo do mar.""",
 """— Eu não sabia se podia — diz a SALDANHA. A cachorrinha se desmancha devagar, e eu guardo a foto."""))
no("bola-sol",["usar","colocar","dar","jogar"],"bola","sol","Rolo a bola até o quadrado de sol. O tapete ondula e me devolve a bola, com um giro no final. Já vi esse giro.")
no("sofa-sentar",["dormir","sentar"],text="Agora não. Tenho medo de sentar e não querer levantar.",at="sala")

# ---------- câmara: a verdade
VERD=P("""Ligo uma ponta do cabo da cafeteira na caixa e a outra na minha mão. Trinta por cento de bateria escorrem do meu pulso para ela. Uma luzinha acende. Depois outra.""",
 """— ...ra trabalhar com a senhora — diz a caixa. — Chefe? Reiniciando. Último registro: a queda. Estive desligada desde então. Temperatura externa: 11,2 graus. Por que a senhora está descalça?""",
 """Eu não consigo falar.""","""— Chefe — repete a SALDANHA. — O seu implante de ouvido registra noventa e seis horas de conversa.""","""Uma pausa.""","""— Com quem a senhora estava falando?""","""As paredes param de respirar.""")
VERD2=P("""O organismo que era um só. O painel que jurava que ela não estava ali. As botas, a manta, a sala. 'Estou aqui. Falo por dentro.' O ouvido que aceita qualquer aparelho que pedir com educação.""",
 """— Bia — diz a voz dentro da minha cabeça, com muito cuidado. — Eu ia contar.""",
 """Dou um passo para trás e encosto na parede. A parede é ele. O chão é ele. Não tem um lugar neste planeta que não seja ele.""",
 """— Você está com medo — diz o mar. — Eu não queria que você tivesse. Foi por isso que eu...""",
 """E a voz some. O ouvido fica vazio. A gruta inteira se fecha em volta de mim como uma mão, sem apertar, e me leva para cima, depressa, com a caixa no colo. O sol. O casco. O ar.""",
 """Ele me pôs de pé em cima da nave e foi embora. Só que ele não tem para onde ir.""")
rule("religar",USE,"cabo","caixa",VERD,[C("cabo","caixa"),G("nucleo"),S(verdade=True)],at="camara")
# A cena continua no próximo gesto dela: responder à voz ou tentar sair.
SOBE=[C("voz"),{"goto":"casco"}]
rule("fugir","ir",None,None,VERD2,SOBE,F("verdade"),at="camara")
rule("confrontar",["falar","ouvir","usar"],"voz",None,"— Quem é você? — pergunto, para dentro do meu próprio ouvido.\n\n"+VERD2,SOBE,[F("verdade"),{"at":"camara"}])
no("caixa-mao",["usar","tocar"],"mao","caixa","Paro com a mão no ar. Mão magnética em cima de uma memória de computador: foi assim que perdi as fotos da formatura. A energia da mão serviria, mas precisa ir por um fio.")
no("caixa-pegar",["pegar","abrir","ligar","usar","empurrar","puxar"],"caixa",text=P("""A caixa pesa pouco, mas estou com uma ideia ruim na cabeça e quero tirar a limpo antes. Se é a SALDANHA que está aqui dentro, desligada, eu vou ligar.""","""— Deixa isso aí, Bia — pede a voz no meu ouvido. — A gente está tão bem."""),at="camara")

# ---------- conversa com a voz (sem contador: depende do lugar e do progresso)
VOZ=V(
 (N(F("cinto")),"— SALDANHA? — chamo. Nada. Só um chiado de água dentro do ouvido, indo e vindo, como concha."),
 ({"at":"camara"},"— SALDANHA — digo, olhando para a etiqueta com o nome dela. — O que tem nesta caixa? Ela não responde. A gruta inteira prende a respiração."),
 ([{"at":"sala"}]+SALA_OK,"— Quem fez isto? — pergunto. — Alguém que gosta de você — diz ela. — Não desce, Bia. Fica mais um pouco. Senta no sofá."),
 ({"at":"sala"},P("— SALDANHA, por que a minha sala está aqui?","— Falta alguma coisa? — pergunta ela, em vez de responder. Parece nervosa, como quem recebe visita. — Eu acho que falta. Você saberia dizer o quê.")),
 ([{"at":"fossa"},F("gelo")],"— SALDANHA? Nada. Só um estalo comprido na pedra, como quem engole em seco."),
 ([{"at":"fossa"},F("luz")],"— Está vendo? É gelo — diz ela. — Gelo é o mar dizendo que não. Vamos subir."),
 ({"at":"fossa"},"— Você tem medo do escuro? — pergunto. — Eu? Não. Eu tenho muito escuro. Quem tem medo é você, e eu fico com o seu por tabela."),
 ({"at":"popa"},"— Esse caranguejo mora de aluguel nessa lata desde sempre — diz a SALDANHA. — Desde sempre? A gente caiu há três dias. — É modo de dizer."),
 ({"at":"algas"},"— Você sabe onde está a popa? — pergunto. — Sei. Quer dizer, imagino. Mas você precisa achar com o seu olho, senão vai me perguntar como eu sei."),
 ({"at":"recife"},"— O que está achando? — pergunta a SALDANHA. — Bonito. — Bonito quanto? — Muito bonito. Ela fica quieta, e a água em volta de mim esquenta um grau."),
 ([{"at":"casco"},N(F("motor"))],P("— Qual é a chance de aparecer terra? — pergunto.","— Nenhuma.","— Nenhuma quanto? Você sempre me dá duas casas decimais.","— Nenhuma vírgula nenhuma — arrisca ela.")),
 ([{"at":"alojamento"},F("motor")],"— Foi você que me cobriu? — pergunto. — Você estava tremendo — repete ela, como se isso explicasse tudo. — Tremer é ruim, não é? Em mim é normal."),
 (F("motor"),"— O painel diz que a caixa de navegação está na fossa. — O painel também diz que eu não existo — responde ela. — Fica mais uns dias. Você nem viu a maré de junho."),
 (F("branquia"),P("— Bia, como é ter joelho?","— Como assim?","— Ele dobra só para um lado. Você não se sente limitada?","Prometo a mim mesma que vou rodar um diagnóstico nela assim que der.")),
 (F("bomba"),"— Precisamos de uma célula de empuxo e do módulo de navegação — digo. — E de calibrar a brânquia para procurar os dois. — Ou você podia morar aqui — sugere ela. — Tem espaço."),
 ({"at":"porao"},"— A água está entrando — aviso. — Ela só quer ver como é aqui dentro — diz a SALDANHA. — Quer dizer. Que perigo."),
 (None,P("— SALDANHA, relatório.","— Você está viva — diz ela. — Eu gostei muito dessa parte.","— Eu quis dizer da nave.","— Ah. Tem um barulho de água no porão. É um barulho lindo, mas você talvez não goste.")))
no("falar-voz",["falar","usar","ouvir"],"voz",text=VOZ)
no("falar-nucleo",["falar","ouvir"],"nucleo",text=V(
 ({"at":"camara"},"— Chefe? — repete a caixa. — A pergunta não era retórica. Com quem a senhora estava falando?"),
 ([F("paz"),{"has":"caneca-mar"}],"— Chefe, a caneca está me encarando — diz a SALDANHA. — Tudo pronto. Cinto, por favor."),
 (F("paz"),"— Ele aceitou fazer a onda, chefe. E deduzo, com 99,98% de certeza, que ele quer mandar um pedaço junto. A senhora tem alguma vasilha?"),
 (F("instalada"),P("— Preciso de uma onda de oitenta metros, chefe. A única entidade capaz de produzi-la está lá fora, sem falar com a senhora.","— O que eu digo para ele?","— Não tenho dados. Mas ele passou quatro dias imitando o meu humor, então deve ser alguém de bom gosto.")),
 (None,P("— Ele se passou por mim por quatro dias? — pergunta a SALDANHA. — E a senhora não notou?","— Ele era mais simpático.","— Isso devia ter sido a primeira pista, chefe. Me leve para o painel."))))
no("nucleo-usar","usar","nucleo",text="— Chefe, eu encaixo no painel da cabine. Não sou um peso de porta.")
no("falar-foto","falar","foto",text="— Eu já volto, tá? — digo para a foto. A Margareth não acredita em promessa de humano, mas mexe uma orelha. Na foto ela não mexe nada, eu sei. Me deixa.")
no("falar-peixes","falar","peixes",text="— Bom dia — digo. O cardume se arruma no formato de um ponto de interrogação e se desfaz.")

# ---------- não largar nada
no("nao-largar",["largar"],[i for i in I if i not in ("caneca-cheia",)],text="Não largo nada neste planeta. As coisas que eu deixo por aí aparecem arrumadas, e isso me incomoda mais do que perder.")
no("nao-largar-2",["largar"],"caneca-cheia",text="Derramar a amostra? Já que enchi, uso.")
no("mao-geral","usar","mao",text=V((F("mao"),"A mão está carregada e procurando metal. Em quê eu uso?"),(None,"Abro e fecho os dedos. O ímã está em 0%. Preciso de uma tomada.")))
no("manual-usar","usar","manual",text="Manual não se usa. Se lê, e geralmente tarde demais.")
no("pegar-cenario-voz","pegar",["voz","mao","olho","pele","branquia"],text="Já vem instalado de fábrica.")
no("colete-usar",["usar","ligar","vestir"],"colete",text="Se eu inflar o colete agora, inflo para sempre. Tem que ser em quem vai afundar, e eu, por enquanto, só afundo por dentro. Em quê?")
no("bola-jogar",["jogar"],"bola",text="Jogo a bola para o alto e pego de volta. Sozinha não tem graça. Essa brincadeira precisa de alguém do outro lado.")
no("caneca-beber","beber","caneca",text="Vazia. Nem café, nem esperança.")
no("nadar",["nadar"],text="Para nadar é só descer do casco. Se a brânquia deixar.")
enter("e-casco","casco",P("""— Olha quanto espaço — diz a SALDANHA, com orgulho, como quem mostra um apartamento.""","""Tiro as botas encharcadas e largo num canto. Dou uma volta pelo casco procurando terra, um navio, um quiosque. Quando volto, as botas estão lado a lado, alinhadas. Fico olhando para elas. Deve ter sido o balanço."""))
enter("e-recife","recife",P("""— Você entrou — diz a SALDANHA. Se ela tivesse pulmão, diria que perdeu o ar. — Está boa a temperatura? Eu posso... quer dizer, ela pode mudar."""))
enter("e-sala","sala",P("""— SALDANHA — digo, devagar. — Eu não estou sozinha neste planeta.""","""— Não — diz ela, quase sem voz. — Não está."""))

# Pares sem regra: verbo USAR sozinho pergunta com o quê (e impede o motor de adivinhar o par).
tem_plain={o for r in R if not r.get("on") and "usar" in r["verb"] and not r.get("with") and not r.get("at")
           for o in ([r["object"]] if isinstance(r.get("object"),str) else r.get("object",[]))}
for i in I:
    if i not in tem_plain: no("usar-so-"+i,USE,i,text="Usar isso com o quê?" if I[i]["portable"] or I[i]["at"]==NONE else "Só com as mãos não resolve. Preciso usar alguma coisa nisso.")

# ===================================================================== DICAS
def hint(id,when,a,b,c): H.append({"id":id,"when":when,"text":[T(a),T(b),T(c)]})
H=[]
hint("cinto",N(F("cinto")),"A fivela é de aço. Eu tenho uma mão que conversa com aço, quando está de bom humor.","A mão magnética está descarregada, e tem uma tomada bem do meu lado.","USAR mão magnética com tomada. Depois USAR mão magnética com cinto.")
hint("furo",N(F("furo")),"Tem água entrando no porão. Preciso de uma tampa que grude sozinha.","A mão magnética transforma metal em ímã. Na bancada do alojamento tem uma bandeja de aço.","PEGAR bandeja, USAR mão magnética com bandeja e, no porão, USAR bandeja com rasgo.")
hint("bomba",N(F("bomba")),"A bomba só precisa de um fusível. Que outro aparelho da nave eu trato com carinho?","A cafeteira tem um fusível parrudo. Vai doer.","ABRIR cafeteira, no alojamento. Depois USAR fusível com bomba, no porão.")
hint("branquia",N(F("branquia")),"Para mergulhar, a brânquia precisa conhecer a água daqui.","Uma amostra do mar, no analisador do porão, vira cartucho. Preciso de alguma coisa para carregar a água.","USAR caneca com mar, no casco. USAR caneca com analisador, no porão. USAR cartucho com brânquia.")
hint("olho",[N(F("trilha")),N(F("olho"))],"A popa caiu para os lados da floresta de algas. O rastro existe, mas só um dos meus olhos veria.","O olho biônico pede o cartão de uma beneficiária. Qualquer uma. Tem uma gaveta embaixo do meu beliche.","ABRIR gaveta, USAR cartão da Margareth com olho biônico e, nas algas, USAR olho biônico.")
hint("trilha",N(F("trilha")),"Agora que o olho funciona, é questão de usar no lugar certo.","As algas escondem um rastro ultravioleta.","Na floresta de algas, USAR olho biônico.")
hint("bicho",N(F("caranguejo")),"O caranguejo não é mau. Ele está mal instalado.","A lata é pequena demais. Tem alguma coisa maior, com tampa, na minha cozinha.","PEGAR panela, no alojamento, e USAR panela com caranguejo.")
hint("boiar",N(F("boiou")),"Cento e vinte quilos não sobem na força do braço.","Na cabine tem uma coisa feita para impedir que os outros afundem.","PEGAR colete, na cabine, e USAR colete com célula de empuxo.")
hint("motor",N(F("motor")),"A célula está boiando ao lado da nave, esperando.","O berço vazio do motor reserva é o lugar dela.","PEGAR célula, no casco, e USAR célula com motor reserva, no porão.")
hint("luz",N(F("luz")),"O sinal vem do fundo da fossa, e lá embaixo não se vê nada.","Tem uma coisa em mim que brilha no máximo sempre que quer me vender ração.","Na fossa, USAR olho biônico. E não pular o anúncio.")
hint("gelo",N(F("gelo")),"Gelo pede calor. O meu único aquecedor é movido a vergonha.","A pele térmica esquenta quando eu passo vergonha na frente de alguém. A SALDANHA conta como alguém. O caderno de poemas conta como vergonha.","Na fossa, USAR caderno de poemas. Depois USAR pele térmica com gelo.")
hint("sala",N({"all":SALA_OK}),"É a minha sala, mas com três detalhes que eu nunca deixaria assim.","A manta, o quadro e o abajur. OLHAR cada um diz como é em casa.","USAR manta, USAR quadro, USAR abajur.")
hint("caixa",N(F("verdade")),"A caixa está sem bateria. Eu tenho bateria de sobra no pulso, mas encostar um ímã nela seria um crime.","Falta um fio entre a mão e a caixa. A cafeteira deixou um de herança.","No fundo, USAR cabo de força com caixa preta.")
hint("responder",[F("verdade"),{"has":"voz"}],"São duas SALDANHAS. Uma está no meu colo.","A outra está no meu ouvido, e parou de respirar.","FALAR com a SALDANHA que não é a caixa. Ou tentar sair.")
hint("instalar",N(F("instalada")),"— A cabine tem um buraco quadrado, chefe. Eu sou quadrada — diz a SALDANHA.","— O painel, chefe.","— USAR SALDANHA com painel, chefe. Quer que eu desenhe?")
hint("paz",N(F("paz")),"— O assunto é com ele, chefe, não comigo. Palavras não vão bastar — diz a SALDANHA.","— Existe uma brincadeira que dispensa tradução. A Margareth é especialista.","— No casco, USAR bola laranja com mar.")
hint("caneca",N({"has":"caneca-mar"}),"— Ele quer conhecer a Margareth, chefe, mas não cabe inteiro na nave — diz a SALDANHA.","— Uma vasilha pequena basta. De preferência com valor sentimental.","— No casco, USAR caneca com mar.")
hint("fim",N(F("__nunca")),"— Tudo pronto, chefe. Só falta decolar.","— Cabine. Cinto. Manche.","— Na cabine, USAR manche.")

# ===================================================================== FINAL
endings={"ja-tem-gente":{"title":"JÁ TEM GENTE","art":"final","text":P(
"""O horizonte se levanta. É uma onda de oitenta metros, lisa como vidro, que chega sem barulho e pega a Caramelo por baixo como quem pega um filhote. Subimos. Lá no alto ela espera, segura a nave no lugar certo, e eu sinto no ouvido, pela última vez neste mar: — Vai.""",
"""— Decolagem suave — anuncia a SALDANHA. — Probabilidade disso: 0,00%. Vou parar de fazer previsões, chefe.""",
"""No caminho, escrevo o relatório para a Agência de Colonização. Campo 'conclusão': 'Planeta inadequado. Já tem gente.' Campo 'quantos': 'Um. É suficiente.'""",
"""Cinquenta e um dias depois, abro a porta de casa. Três quilos de fúria caramelo atravessam a sala, me atropelam, choram, me xingam, me lambem e correm para se esfregar na minha cama sem nenhum motivo. Depois ela volta, deita de barriga para cima no quadrado de sol e me perdoa.""",
"""Ponho a caneca na mesinha, do lado do sofá, debaixo do abajur aceso.""",
"""A Margareth levanta uma orelha. Depois a outra. Vai até a mesa, cheira a caneca, olha para mim, olha para a caneca, e late.""",
"""A água faz uma ondinha.""",
"""E late de volta.""",
"""FIM""")}}

def A(id,scene,role): return {"file":f"art/{id}.png","width":320,"height":200,"status":"final","scene":scene,"role":role}
art={k:A(k,s,r) for k,s,r in [("queda","intro","abertura"),("cabine","cabine","cena"),("alojamento","alojamento","cena"),("porao","porao","alagado"),
 ("porao-seco","porao","seco"),("casco","casco","cena"),("casco-tempestade","casco","depois da verdade"),("recife","recife","cena"),("algas","algas","cena"),
 ("popa","popa","cena"),("fossa","fossa","cena, escura"),("fossa-luz","fossa","iluminada pelo anúncio"),("sala","sala","cena"),("camara","camara","cena"),("porao-tapado","porao","rasgo tapado"),("fossa-aberta","fossa","gelo derretido"),("popa-panela","popa","caranguejo de casa nova"),("popa-vazia","popa","sem a célula"),("sala-errada","sala","quadro virado, luz apagada"),("sala-escura","sala","luz apagada"),("sala-quadro","sala","quadro virado"),("foto","foto","easter egg"),("final","final","final exclusivo")]}
L["fossa"]["art"]=[{"when":F("gelo"),"art":"fossa-aberta"},{"when":F("luz"),"art":"fossa-luz"},{"art":"fossa"}]
L["popa"]["art"]=[{"when":F("boiou"),"art":"popa-vazia"},{"when":F("caranguejo"),"art":"popa-panela"},{"art":"popa"}]
L["sala"]["art"]=[{"when":[F("quadro"),F("abajur")],"art":"sala"},{"when":F("abajur"),"art":"sala-quadro"},{"when":F("quadro"),"art":"sala-escura"},{"art":"sala-errada"}]

# with em lista vira regras separadas; __nunca é a flag que nunca acende.
flags["__nunca"]=False
for r in R:
    if r.get("text") is None: r.pop("text",None)

FB={"falar":"Falo sozinha. Já é o segundo sinal de alerta do manual da astronauta.","comer":"Comer isso? Ainda não chegamos nesse capítulo.",
 "quebrar":"Já quebrei uma nave esta semana. Chega.","jogar":"Jogar isso não ajuda, e eu tenho pouca coisa.","vestir":"Não é do meu tamanho nem do meu estilo.",
 "abrir":"Isso não abre.","empurrar":"Empurro. Nada empurra de volta, o que já é uma vitória.","puxar":"Puxo. Nada.","cheirar":"Cheira a maresia. Aqui tudo cheira a maresia.",
 "ouvir":"Escuto. Água. Sempre água.","tocar":"Encosto. Nada acontece.","dar":"Ninguém aqui quer isso.","encher":"Encher isso? Não.","beber":"Não vou beber isso."}
def_={"format":"aw-adventure/1","meta":meta,"intro":intro,"start":{"location":"cabine"},"flags":flags,"locations":L,"items":I,"rules":R,"hints":H,"endings":endings,"art":art,
 "testing":{"explore":{"drop":False,"limit":900000}},
 "ui":{"clearEachTurn":True,"fullPage":True,"buttons":["olhar","pegar","usar","falar","abrir","dica"]},
 "lexicon":{"verbs":{"jogar":["atirar","arremessar","lancar"],"vestir":["calcar"],"encher":["preencher"],"trocar":["permutar"],"girar":["virar","rodar"],
   "nadar":["mergulhar"],"dormir":["deitar"],"sentar":["sentar se"]},"ignore":["alta"]},
 "messages":{"unknownVerb":"Não entendi, e olha que eu falo três línguas. Tenta de outro jeito. (AJUDA mostra exemplos.)","unknownNoun":"Não vejo nada disso por aqui. Vejo água. Quer água?",
  "needObject":"O que eu devo {verb}?","taken":"Pego {item}.","alreadyHave":"Já está comigo.","cantTake":"Isso fica onde está.","notCarrying":"Não estou com isso.",
  "noExit":"Por aí não tem nada. Bom, tem água.","exitBlocked":"Por aí não dá.","where":"Ir para onde?","inventoryEmpty":"Não carrego nada.","inventory":"Comigo: {list}.",
  "noSpecial":"Nada de especial. Alguma coisa neste planeta tinha que não ser.","nothingHappens":"Nada acontece. Combina com o horizonte.","cantUse":"Penso no assunto com carinho e concluo que não.",
  "wait":"Espero. O mar também.","youSee":"Por aqui: {list}.","ended":"Acabou. Digite REINICIAR se quiser cair de novo.","takenAllNone":"Não tem mais nada solto para levar.",
  "noHint":"Nenhuma dica agora.",
  "help":T("""Toque num verbo (OLHAR, PEGAR, USAR, FALAR, ABRIR) e depois numa palavra. USAR pede dois objetos quando faz sentido: a coisa e onde usá-la. As palavras com seta são saídas. Se preferir escrever: EXAMINAR PAINEL, PEGAR CANECA, USAR X COM Y, FALAR COM SALDANHA, JOGAR BOLA, SUBIR, DESCER, NORTE, INVENTÁRIO. Acentos são opcionais. DICA vai de um empurrãozinho até a resposta, se você insistir. O jogo salva sozinho e não tem como ficar presa sem saída."""),
  "fallback":FB}}
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','adventures','nada-a-vista','adventure.json')
json.dump(def_,open(out,'w'),ensure_ascii=False,indent=1)
print(len(L),'locais',len(I),'itens',len(R),'regras',len(art),'imagens')
