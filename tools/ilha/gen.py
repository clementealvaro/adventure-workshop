# CONTÉM SPOILERS. Gera adventures/ilha-camaleao/adventure.json (fonte do texto da Ilha Camaleão).
# Argumento original: Gustavo (amigo do Álvaro). Adaptação, puzzles e texto: Claude.
import json, os
HERE='@aqui'; INV='@inventario'; NONE='@nenhum'
def T(s): return ' '.join(s.split())
def P(*ps): return '\n\n'.join(T(p) for p in ps)
FACES=['o sol','a lua','o olho','a cruz']

meta={"id":"ilha-camaleao","title":"ILHA CAMALEÃO · DESTINATÁRIO DESCONHECIDO","version":"1.0.0","kind":"aventura","scale":"P","language":"pt-BR",
 "search":"Aventura gráfica de texto com cara de Amiga: 1942, um sargento do Correio Aéreo Nacional é derrubado numa ilha da foz do Pará e encontra nazistas, um farol apagado e um templo antigo. Verbos clicáveis estilo SCUMM ou parser em português.",
 "note":"CONTÉM SPOILERS. Aventura real do Álvaro: ele não deve ler este arquivo. Argumento original de Gustavo."}

intro={"art":"queda","text":P(
"""Setembro de 1942, foz do Rio Pará. Faz três semanas que o Brasil declarou guerra à Alemanha, e eu, sargento Juvenal Ferraz, alistado de peito aberto para ir matar nazista na Europa, fui promovido a carteiro.""",
"""Correio Aéreo Nacional. Um Waco amarelo de lona e arame, meia tonelada de saudade alheia no bagageiro e a rota que ninguém quer: levar charque, carta e encomenda para o faroleiro da Ilha Camaleão, um pontinho de mato no meio da baía onde nem o Diabo tem endereço.""",
"""Hoje, a dez minutos da ilha, apareceu na minha cauda um avião com cruz preta nas asas. Na foz do Pará. Em 1942. Dei uma boa risada.""",
"""Depois ele atirou.""",
"""(Clique num verbo e depois numa palavra, ou escreva o que quer fazer, em português. AJUDA mostra exemplos. O jogo salva sozinho.)""")}

flags={"malote-livre":False,"malote-aberto":False,"farol-aberto":False,"almofada-molhada":False,"cao-alimentado":False,
 "fardado":False,"portao-aberto":False,"telegrama-cortado":False,"face":0,"porta-aberta":False,"altar-ativo":False,
 "vogt-no-sino":False,"conversa-bene":0,"conversa-krause":0,"falou-faroleiro":False}

L={}
L["praia"]={"name":"Praia dos destroços","nouns":["praia","areia"],"art":"praia",
 "description":[{"when":{"flag":"malote-livre"},"text":T("""Uma faixa de areia escura entre o mangue e a baía. O meu Waco está aqui, se é que dá para chamar assim: de bico enterrado na areia, a asa quebrada escorada torta do jeito que eu deixei, a hélice em pedaços. O caixote de provisões arrebentou e tem feijão para todo lado; os caranguejos estão fazendo a festa. Ao norte, uma trilha entra na mata.""")},
  {"text":T("""Uma faixa de areia escura entre o mangue e a baía. O meu Waco está aqui, se é que dá para chamar assim: de bico enterrado na areia, uma asa quebrada caída por cima da carga, a hélice em pedaços espalhados. O caixote de provisões arrebentou e tem feijão para todo lado; os caranguejos estão fazendo a festa. Debaixo da asa caída aparece a ponta de lona do malote do correio. Ao norte, uma trilha entra na mata.""")}],
 "exits":{"norte":{"to":"mata","aliases":["trilha","mata"]}}}
L["mata"]={"name":"Trilha na mata","nouns":["mata","trilha"],"art":"mata",
 "description":T("""Uma trilha estreita no meio da mata, debaixo de açaizeiros e de uma nuvem de mosquitos que me recebe como se eu fosse o almoço da semana. Alguém passou por aqui faz pouco tempo, de bota de sola grossa: tem pegada funda na lama e ponta de cigarro estrangeiro. Ao sul fica a praia. A leste, por cima das árvores, aparece a ponta branca de um farol. Ao norte, a trilha desce na direção de um cheiro de óleo diesel."""),
 "exits":{"sul":{"to":"praia","aliases":["praia"]},"leste":{"to":"farol","aliases":["farol"]},"norte":{"to":"enseada","aliases":["enseada","diesel"]}}}
L["farol"]={"name":"Farol da Ilha Camaleão","nouns":["farol","torre branca"],"art":"farol",
 "description":[{"when":{"flag":"farol-aberto"},"text":T("""O térreo do farol, que é cozinha, quarto e sala do Seu Bené: um fogão de lenha, uma rede, um rádio de válvula sem válvula e um santinho de São Cristóvão em cada parede. A escada em caracol sobe para a lanterna, apagada por ordem dos alemães. Seu Bené fica sentado na rede, com uma espingarda velha no colo. A saída é para oeste.""")},
  {"text":T("""O farol da Ilha Camaleão: uma torre branca descascada, com o vidro lá de cima apagado. A porta de ferro está trancada e tem um papel pregado nela. Lá dentro alguma coisa se mexe: a cortina da janelinha baixa balança e volta para o lugar. A trilha volta para oeste.""")}],
 "exits":{"oeste":{"to":"mata","aliases":["mata","trilha"]},"fora":{"to":"mata"}}}
L["enseada"]={"name":"Enseada dos alemães","nouns":["enseada","barranco"],"art":"enseada",
 "description":[{"when":{"flag":"portao-aberto"},"text":T("""Do alto do barranco vejo a enseada inteira: água parada, um cais de madeira nova e, encostado nele, um submarino comprido e cinzento. O portão da cerca de arame farpado está aberto, e o guarda me bate continência cada vez que eu passo. Perto da lavanderia, o varal e o cachorro, dormindo de barriga cheia. A trilha volta para o sul; a base fica ao norte.""")},
  {"when":{"item":"uniforme","in":"enseada"},"text":T("""Do alto de um barranco coberto de mato vejo a enseada inteira: água parada, um cais de madeira nova e, encostado nele, um submarino comprido e cinzento, com um número pintado na torre. Uma cerca de arame farpado fecha o caminho até a base, com um portão e um guarda de capacete. Deste lado da cerca, escondido do portão por um barracão de lavanderia, tem um varal com um uniforme de oficial secando, e amarrado perto dele, um cachorro. A trilha volta para o sul; o portão fica ao norte.""")},
  {"text":T("""Do alto de um barranco coberto de mato vejo a enseada inteira: água parada, um cais de madeira nova e, encostado nele, um submarino comprido e cinzento, com um número pintado na torre. Uma cerca de arame farpado fecha o caminho até a base, com um portão e um guarda de capacete. Deste lado da cerca, atrás da lavanderia, sobrou no varal só cueca alemã, e o cachorro dorme de barriga cheia. A trilha volta para o sul; o portão fica ao norte.""")}],
 "exits":{"sul":{"to":"mata","aliases":["mata","trilha"]},
  "norte":{"to":"base","aliases":["portao","base","cerca"],"when":{"flag":"portao-aberto"},
   "else":[{"when":{"flag":"fardado"},"text":T("""Ando até o portão de peito estufado, como oficial que se preze. O guarda bate continência, mas não abre: — Papiere, Herr Leutnant! E estende a mão. Faço cara de quem esqueceu os papéis na outra farda e volto devagar para o mato.""")},
    {"text":T("""Mal ponho a cara fora do mato e o guarda levanta o fuzil: — HALT! Mergulho de volta na moita e fico lá, abraçado com uma formiga, até ele desistir. Com farda do Correio e cara de brasileiro, por esse portão eu não passo.""")}]}}}
L["base"]={"name":"Base do submarino","nouns":["base","cais"],"art":"base",
 "description":T("""Dentro da cerca, a base alemã: um cais de tábua nova, o submarino encostado, ressonando óleo, e, amarrado numa boia, um hidroavião com cruz preta nas asas. Foi esse desgraçado que me derrubou. Está tudo estranhamente vazio: só um marinheiro dormindo numa rede entre dois coqueiros, e uma fileira de cabos elétricos que sai de um gerador e some na mata, a leste, por uma picada aberta a facão. A oeste, um barracão de madeira com uma antena no teto. O portão fica ao sul."""),
 "exits":{"sul":{"to":"enseada","aliases":["portao","enseada"]},"oeste":{"to":"barracao","aliases":["barracao","comando"]},"dentro":{"to":"barracao"},
  "leste":{"to":"templo","aliases":["picada","cabos","templo"]}}}
L["barracao"]={"name":"Barracão do comando","nouns":["barracao","comando"],"art":"barracao",
 "description":T("""O barracão do comando alemão. Uma mesa de campanha coberta de papel, um mapa da ilha preso na parede, um rádio enorme cheio de luzinhas e, debruçado em cima dele, o operador, dormindo com um fone num ouvido só e a boca aberta. Um ventilador de teto gira devagar, ameaçando a papelada. A saída é para leste."""),
 "exits":{"leste":{"to":"base","aliases":["base","cais"]},"fora":{"to":"base"}}}
L["templo"]={"name":"O templo","nouns":["templo","clareira","ruinas"],"art":"templo",
 "description":T("""No meio da ilha, a mata se abre numa clareira de pedra. O templo sai do chão como um dente velho: degraus, colunas comidas de raiz e, na fachada, um mural enorme entalhado. A boca do templo é um poço escuro por onde os cabos dos alemães descem, presos em estacas, com lâmpadas penduradas iluminando uma rampa em espiral que vai para baixo. A picada volta para oeste."""),
 "exits":{"oeste":{"to":"base","aliases":["base","picada"]},"baixo":{"to":"torre","aliases":["rampa","poco","torre","espiral"]},"dentro":{"to":"torre"}}}
L["torre"]={"name":"Fundo da torre","nouns":["torre","antecamara","sala redonda"],"art":"torre",
 "description":[{"when":{"flag":"vogt-no-sino"},"text":T("""O fundo da torre. O sino dos alemães uiva como cachorro em noite de lua, cheio de luz azul pelas frestas, com o doutor Vogt trancado lá dentro. Os cabos correm pelo chão, zumbindo, e entram pela porta redonda até a câmara do fundo. O Krause, encostado na parede, finge estudar um entalhe. A rampa sobe para o templo.""")},
  {"when":{"flag":"altar-ativo"},"text":T("""O fundo da torre, uma sala redonda cheia de cabo, gerador e alemão. No meio, o sino de metal zumbe, com os cabos ligados até a câmara do fundo, e o doutor Vogt anda em volta dele consultando o relógio e espiando a rampa, à espera de Berlim. O Kapitänleutnant Krause fuma encostado na parede. A rampa sobe para o templo.""")},
  {"when":{"flag":"porta-aberta"},"text":T("""O fundo da torre, uma sala redonda cheia de cabo, gerador e alemão. No meio, o sino de metal zumbe. A porta redonda de pedra afundou no chão e deixou aberta a passagem para a câmara do fundo, de onde sai um vento frio. O Kapitänleutnant Krause fuma encostado na parede. A rampa sobe para o templo.""")},
  {"text":T("""Desço a rampa em espiral por um tempão, rodando em volta de um poço sem fundo, enquanto passam nas paredes entalhes de cidades vermelhas, gente de olho grande trabalhando em minas, guerras, estrelas. A torre do templo sobe pouco e desce muito, como o meu soldo. Lá embaixo, a rampa termina numa sala redonda cheia de alemão: um gerador, um emaranhado de cabos e, no meio, uma geringonça de metal em forma de sino, do tamanho de um carro, zumbindo. Do lado dela, dois homens discutem: um magro de jaleco branco por cima da farda preta da SS e um oficial de marinha barbudo, de braços cruzados. Na parede do fundo, uma porta redonda de pedra, lacrada, com um disco de pedra preta no centro. A rampa sobe para o templo.""")}],
 "exits":{"cima":{"to":"templo","aliases":["rampa","templo","espiral"]},
  "dentro":{"to":"camara","aliases":["camara","porta redonda","passagem"],"when":{"flag":"porta-aberta"},"else":"A porta redonda de pedra está lacrada. Os alemães tentaram de tudo, pelo jeito: tem marca de broca, de pé de cabra e até de dinamite em volta. Nada."}}}
L["camara"]={"name":"A câmara da âncora","nouns":["camara"],"art":"camara",
 "description":[{"when":{"flag":"vogt-no-sino"},"text":T("""A câmara redonda, alta como uma igreja, com estrelas entalhadas acesas nas paredes. Sobre o altar flutua a esfera de cristal escuro, agora cheia de raios azuis que correm pelos cabos dos alemães e sobem até o sino. A faísca lá dentro pisca rápido, aflita. A saída é pela porta redonda.""")},
  {"when":{"flag":"altar-ativo"},"text":T("""A câmara redonda, alta como uma igreja, com as estrelas das paredes acesas. Sobre o altar flutua a esfera de cristal escuro, livre da concha de pedra, que se abriu como uma flor. Os alemães prenderam garras de cobre na base do altar, ligadas por cabos ao sino lá de fora. Dentro da esfera, uma faísca azul pisca devagar, como um coração. A saída é pela porta redonda.""")},
  {"text":T("""Uma câmara redonda, alta como uma igreja, com as paredes cobertas de estrelas entalhadas. No meio, sobre um altar de pedra, uma esfera de cristal escuro do tamanho de uma melancia flutua presa dentro de uma concha de pedra fechada, e lá dentro uma faísca azul pisca devagar, como um coração. Na frente do altar tem um encaixe redondo do tamanho de um punho. O doutor da SS rodeia a concha apalpando, medindo com régua e xingando em alemão. A saída é pela porta redonda.""")}],
 "exits":{"fora":{"to":"torre","aliases":["porta redonda","torre","sala"]}}}

I={}
def item(id, name, nouns, at, desc, portable=True, **kw):
    d={"name":name,"nouns":nouns,"at":at,"portable":portable,"description":desc}
    d.update(kw); I[id]=d
# --- Praia
item("waco","o Waco",["waco","aviao","biplano","destrocos","motor"],"praia",
 T("""Meu Waco CPF-5, amarelo-canário, orgulho do Correio Aéreo Nacional e, desde hoje, recife artificial. O motor é sucata, o rádio é sucata e eu, por milagre, só tenho um galo na testa. Na lona da fuselagem dá para contar os furos de bala. Dezessete. O alemão atirava bem."""),False,label="Waco")
item("asa","a asa caída",["asa","longarina"],"praia",
 [{"when":{"flag":"malote-livre"},"text":"A asa de baixo, quebrada, escorada torta na areia. Fica assim. Eu também ficaria."},
  {"text":T("""A asa de baixo quebrou na queda e desabou em cima do bagageiro. Madeira, lona e uns cem quilos de azar. Debaixo dela aparece a ponta do malote do correio. Com as mãos não levanto isso nem com reza; precisava de uma coisa comprida e dura para fazer de alavanca.""")}],False,label="asa")
item("malote-preso","o malote preso",["malote","lona","ponta","correspondencia"],"praia",
 "A ponta de lona do malote do correio, presa debaixo da asa caída. Toda a correspondência da ilha está lá dentro, esperando a boa vontade de cem quilos de madeira.",False,
 visibleWhen={"not":{"flag":"malote-livre"}},label="malote")
item("helice","um pedaço de hélice",["helice","pa","pedaco","remo"],"praia",
 T("""Um pedaço de pá da hélice, de madeira laminada, comprido feito um remo, com a ponta forrada de latão. Inteiro, servia para voar. Assim, serve para pouca coisa. Para alguma coisa, talvez."""),adjectives=["quebrada","madeira"])
item("caixote","o caixote de provisões",["caixote","provisoes","carga","feijao","caranguejos"],"praia",
 [{"when":{"item":"charque","in":"praia"},"text":T("""As provisões do faroleiro, arrebentadas na areia. O feijão virou banquete de caranguejo; a lata de querosene amassou, furou e vazou toda. Sobrou inteiro um pacote de charque.""")},
  {"text":"As provisões do faroleiro, arrebentadas na areia. O feijão virou banquete de caranguejo e a lata de querosene vazou toda. Os caranguejos me olham como quem pergunta se tem sobremesa."}],False,label="caixote")
item("charque","um pacote de charque",["charque","carne","pacote","carne seca"],"praia",
 T("""Um pacote de charque de Pelotas, embrulhado em folha do Correio do Povo. Salgado como a minha sorte e duro como a minha cabeça. Cheira forte. Qualquer bicho num raio de um quilômetro sabe que isso existe."""))
item("malote","o malote",["malote","bolsa","saco","lona"],NONE,
 T("""O malote do Correio Aéreo Nacional: lona grossa, alça de couro e, por dentro, forro de borracha para aguentar chuva amazônica. Não passa água, não passa poeira, não passa nada. Foi feito para isso."""),consumable=False)
item("carta","uma carta",["carta","envelope"],NONE,
 T("""Envelope azul, letra redonda de moça: 'Sr. Benedito Pinheiro, faroleiro, Ilha Camaleão'. Remetente: Rosinha, Belém do Pará. É a única carta que sobreviveu inteira; as outras viraram sopa de água salgada."""))
item("encomenda","uma encomenda",["encomenda","embrulho","pacote pardo"],NONE,
 T("""Um embrulho de papel pardo amarrado com barbante, para o 'Sr. Benedito Pinheiro'. Pelo peso e pelo barulho, é garrafa. Abrir encomenda dos outros é crime federal. Por outro lado, estou numa ilha cheia de nazista."""))
item("carimbo","o carimbo",["carimbo"],NONE,
 T("""O carimbo da agência, cabo de madeira e borracha gasta: 'DESTINATÁRIO DESCONHECIDO', com as asinhas do Correio Aéreo em volta. É o carimbo que a gente bate na carta que não acha dono. Às vezes acho que bateram um desses em mim."""))
item("almofada","a almofada de carimbo",["almofada","tinta"],NONE,
 [{"when":{"flag":"almofada-molhada"},"text":"A almofada de carimbo, roxa e molhadinha, com cheiro de alambique. Pronta para trabalhar."},
  {"text":"A almofada de carimbo da agência, seca como o sertão em outubro. A tinta roxa virou uma crosta rachada. Precisava de um pouco de líquido, e não qualquer líquido: água só faz lama."}],adjectives=["carimbo"])
item("cachaca","uma garrafa de cachaça",["cachaca","garrafa","pinga","aguardente"],NONE,
 T("""Cachaça de Abaetetuba, das boas, com rótulo de um galo cantando. Cinquenta graus de álcool e duzentos de saudade. Serve para beber, para desinfetar ferida e, dizem, para tirar mancha de quase tudo."""))
# --- Mata
item("pegadas","as pegadas",["pegadas","pegada","lama","bota","botas"],"mata","Pegada de bota militar, sola com cravo. Vai e volta da enseada para o norte, muitas vezes. Ninguém anda tanto assim numa ilha sem motivo.",False,clickable=False)
item("cigarros","as pontas de cigarro",["cigarro","cigarros","ponta","pontas","bituca"],"mata","Juno, cigarro alemão. Esse povo está fumando no meu país sem pagar imposto.",False,clickable=False)
item("mosquitos","os mosquitos",["mosquitos","mosquito","carapana","nuvem"],"mata","Carapanã do Pará, do tamanho de um teco-teco. Se os alemães tivessem uma força aérea assim, já tinham ganhado a guerra.",False,clickable=False)
# --- Farol
item("porta-farol","a porta do farol",["porta","janela","cortina","janelinha"],"farol",
 [{"when":{"flag":"farol-aberto"},"text":"A porta de ferro do farol, agora aberta. Do lado de dentro, uma tranca de madeira do tamanho de uma perna."},
  {"text":"Uma porta de ferro grossa, pintada de branco há muito tempo, trancada por dentro. Do lado, uma janelinha com cortina. Embaixo da porta, uma fresta de dois dedos, por onde sai cheiro de café requentado."}],False,label="porta")
item("aviso","um aviso alemão",["aviso","papel","edital","bekanntmachung"],"farol",
 T("""Um papel datilografado em alemão: 'BEKANNTMACHUNG. Das Leuchtfeuer bleibt AUS. Zuwiderhandlung wird bestraft.' Embaixo, uma assinatura grande e mandona: Krause, Kapitänleutnant. Não falo alemão, mas reconheço ordem de oficial quando vejo uma. O que não tem é carimbo; o canto do papel está em branco, com um quadradinho desenhado esperando por ele."""),adjectives=["alemao"])
item("faroleiro","o faroleiro",["faroleiro","bene","benedito","velho","voz","alguem"],"farol",
 [{"when":{"flag":"farol-aberto"},"text":T("""Seu Benedito Pinheiro, faroleiro da Ilha Camaleão há trinta anos: magro, de camiseta regata, bigode de vassoura e uma espingarda de caça que não deve atirar desde a Revolução de 30. Tem cara de quem fala pouco com gente e muito com santo.""")},
  {"text":"Não vejo ninguém, mas atrás da cortina da janelinha alguém respira alto e fica muito quieto. Quieto do jeito que só fica quem está com uma arma na mão."}],False,label="faroleiro")
item("lanterna","a lanterna do farol",["lanterna","escada","lente","luz"],"farol","Lá em cima, a lente do farol, apagada por ordem dos alemães. Os navios passam no escuro e o Seu Bené reza para não ter naufrágio na conta dele.",False,visibleWhen={"flag":"farol-aberto"},clickable=False)
# --- Enseada
item("guarda","o guarda",["guarda","sentinela","soldado","alemao"],"enseada",
 [{"when":{"flag":"portao-aberto"},"text":"O guarda do portão, que agora me bate continência com um respeito que nem o meu sargento tem por mim."},
  {"text":"Um soldado alemão de capacete, fuzil no ombro e cara de quem nunca na vida passou num portão sem papel carimbado. Daqui do mato ele não me vê."}],False,label="guarda")
item("cachorro","o cachorro",["cachorro","cao","pastor","bicho","corrente"],"enseada",
 [{"when":{"flag":"cao-alimentado"},"text":"O pastor-alemão, de barriga cheia de charque gaúcho, dorme de pata para cima. Agora ele é patriota."},
  {"text":T("""Um pastor-alemão magro de dar dó, com as costelas aparecendo, amarrado numa corrente perto do varal. Pela cara, faz três semanas que só come resto de chucrute de lata. Me fareja de longe e rosna baixinho.""")}],False,label="cachorro")
item("varal","o varal",["varal","lavanderia","roupa","cueca"],"enseada","Um varal atrás da lavanderia, escondido do portão. Roupa de marinheiro alemão secando ao sol brasileiro, que é o único que eles vão conquistar.",False,clickable=False)
item("uniforme","um uniforme de oficial",["uniforme","farda","dolma","quepe","roupa de oficial"],"enseada",
 T("""Um uniforme de oficial da Kriegsmarine, azul-escuro, com galão dourado e quepe pendurado no mesmo pregador. Do tamanho de um homem baixo e gordo. Eu sou um homem baixo e magro. Dá."""),adjectives=["oficial","alemao"])
item("submarino-longe","o submarino",["submarino","uboot","u-boot"],"enseada","Um U-boot cinzento, comprido como uma rua de Belém. Dentro do meu país. Sem pedir licença.",False,clickable=False)
item("passe","o aviso carimbado",["passe","aviso","papel","salvo-conduto","documento"],NONE,
 T("""O aviso do Krause, agora com um carimbo roxo no canto: 'DESTINATÁRIO DESCONHECIDO', asinhas e tudo. Com a assinatura do lado, parece documento do Reich. Parece até documento do Vaticano."""),adjectives=["carimbado"])
item("lamina","uma lâmina de barbear",["lamina","gillette","navalha"],NONE,"Uma lâmina Gillette, embrulhada em papel, que veio no bolso do dólmã. Afiada o bastante para cortar papel com a precisão de um cirurgião.",adjectives=["barbear"])
# --- Base
item("submarino","o submarino",["submarino","uboot","u-boot","torre"],"base","De perto, o U-boot é ainda maior e mais feio. Entrar? Nem a pau. Já basta ter caído de avião, não vou afundar de submarino no mesmo dia.",False,label="submarino")
item("hidroaviao","o hidroavião",["hidroaviao","arado","cruz"],"base",T("""Um Arado com flutuadores e cruz preta nas asas. Foi ele. Pensei em furar o tanque dele. Pensei melhor: a guerra é minha, mas a explosão também ia ser."""),False,label="hidroavião")
item("marinheiro","o marinheiro",["marinheiro","rede"],"base","Um marinheiro alemão dormindo numa rede entre dois coqueiros, chapéu na cara. Em três semanas já aprendeu o melhor do Brasil.",False,clickable=False)
item("cabos","os cabos",["cabos","cabo","gerador","fios"],"base","Uma fileira grossa de cabos que sai do gerador e some a leste, pela picada. Seja lá o que os alemães foram fazer no meio da mata, precisa de muita eletricidade.",False,clickable=False)
# --- Barracão
item("operador","o operador de rádio",["operador","funker","radiotelegrafista","soldado"],"barracao","Um rapaz loiro de fone no ouvido, babando no braço. Acordar o único alemão que dorme em serviço seria crime contra duas pátrias.",False,label="operador")
item("radio","o rádio",["radio","teleimpressora","aparelho"],"barracao","Um rádio militar com teleimpressora acoplada, cheio de luzinhas. Do lado dele, na fita de papel que sai da máquina, tem uma mensagem recém-chegada.",False,label="rádio")
item("telegrama","um telegrama",["telegrama","fita","mensagem","papel"],"barracao",
 [{"when":{"flag":"telegrama-cortado"},"text":"A fita do telegrama, agora com uma emenda caprichada no meio: 'AN DR VOGT STOP SPRUNG GENEHMIGT STOP BERLIN'. Não sei o que é Sprung, mas genehmigt tem cara de coisa boa."},
  {"text":T("""Uma tira de papel da teleimpressora, recém-saída da máquina: 'AN DR VOGT STOP SPRUNG NICHT GENEHMIGT STOP WARTEN SIE STOP BERLIN'. Alemão eu não falo, mas NICHT eu conheço do cinema: é o que o vilão grita antes de levar um soco. Quer dizer 'não'. Tem um tal doutor Vogt esperando uma resposta de Berlim, e a resposta é não.""")}],adjectives=["berlim"])
item("mapa","o mapa",["mapa","parede"],"barracao",T("""Um mapa da ilha feito à mão. A enseada, o farol e, a leste da base, um círculo vermelho: TEMPEL. Num canto, desenhado a lápis, um corte do templo: uma torre que sobe pouco e desce muito, terminando numa câmara marcada com um X. Ao lado do X, alguém escreveu ANKER e sublinhou duas vezes."""),False,label="mapa")
item("mesa","a mesa",["mesa","papelada","papeis"],"barracao",
 [{"when":{"item":"pedra","in":"barracao"},"text":"Uma mesa de campanha coberta de relatório, recibo e papel carbono. Segurando a pilha contra o vento do ventilador, um peso de papel de pedra. Do lado, um caderno de capa preta."},
  {"text":"Uma mesa de campanha coberta de relatório, recibo e papel carbono, agora voando para todo lado com o ventilador. Do lado, um caderno de capa preta."}],False,label="mesa")
item("caderno","o caderno de Vogt",["caderno","diario","notas","vogt"],"barracao",
 P("""Um caderno de capa preta: 'Dr. H. Vogt, Ahnenerbe'. Está todo em alemão, mas o doutor desenha melhor do que escreve. Numa página, ele desenhou a porta redonda de um templo, com um disco de pedra no centro, e do lado o desenho deste peso de papel. Entre os dois, um sinal de igual e três pontos de interrogação.""",
  """Na página seguinte, o disco de novo, com quatro desenhos em volta: sol, lua, olho, cruz. O sol está riscado, a lua riscada, o olho riscado. Na cruz, ele escreveu: 'Unsinn! Kritzelei der Missionare.' Unsinn eu não sei o que é, mas, pelo jeito que está sublinhado três vezes, é xingamento. E Missionare até eu entendo."""),False,label="caderno",adjectives=["preto"])
FACE_TXT=lambda pre,post: [{"when":{"flag":"face","is":i},"text":T(pre+FACES[i]+post)} for i in range(4)]
item("pedra","um peso de papel de pedra",["pedra","peso","peso de papel"],"barracao",
 [{"when":{"flag":"face","is":i},"text":T(f"""Um disco grosso de pedra preta polida, do tamanho de um punho, com quatro desenhos em volta, um em cada quarto: um sol, uma lua, um olho e uma cruz. Agora o de cima é {FACES[i]}. Tem uma coisa esquisita nele: está sempre morno, e de vez em quando vibra um pouquinho, como se alguém, muito longe, tivesse encostado nele.""")} for i in range(4)],
 adjectives=["preta","papel"])
# --- Templo
item("mural","o mural",["mural","fachada","entalhe","figuras","desenhos"],"templo",
 P("""O mural conta uma história em figuras. No alto, uma estrela vermelha. Dela descem homenzinhos de cabeça grande e olho enorme, com uma cruz no peito, e os índios se ajoelham.""",
  """Mais embaixo, os homenzinhos entregam duas pedras redondas iguais, ligadas por uma linha de luz: uma fica na mão de um índio, a outra é posta numa porta. Embaixo de tudo, uma fila de índios carrega uma bola brilhante para dentro da terra.""",
  """Duas pedras iguais e uma linha entre elas. Isso é religião ou é eletricidade. Ou as duas coisas, que no Pará não é raro."""),False,label="mural")
# --- Torre
item("disco","a porta redonda",["disco","porta","porta redonda","roda","lacre"],"torre",
 [{"when":{"flag":"porta-aberta"},"text":"A porta redonda afundou inteira no chão. Ficou só o buraco, alto como dois homens, dando para a câmara do fundo."}]+
 [{"when":{"flag":"face","is":i},"text":T(f"""Uma roda de pedra da altura de dois homens, lacrando a passagem. No centro, um disco de pedra preta polida com quatro desenhos em volta: sol, lua, olho e cruz. Agora o de cima é {FACES[i]}. É idêntico ao peso de papel do barracão, só que cravado na porta. Em volta, marca de broca, de pé de cabra e de dinamite. Nada fez efeito.""")} for i in range(4)],
 False,label="porta redonda")
item("sino","o sino",["sino","glocke","maquina","geringonca","portinhola"],"torre",
 [{"when":{"flag":"vogt-no-sino"},"text":"O sino uiva e treme, com luz azul saindo pelas frestas da portinhola trancada. O doutor está lá dentro, rumo ao futuro, ou pelo menos é o que ele acha."},
  {"text":T("""Um sino de metal da altura de um carro, cheio de bobina, com uma portinhola na lateral. Numa plaquinha: DIE GLOCKE. Zumbe e cheira a tempestade. Os cabos dele correm pelo chão até a porta redonda. Entrar numa máquina nazista que ninguém sabe para onde vai? Não, obrigado. Já bastou o Waco.""")}],False,label="sino")
item("vogt","o doutor Vogt",["vogt","doutor","cientista","jaleco","ss","magro"],"torre",
 [{"when":{"flag":"vogt-no-sino"},"text":"Trancado dentro do sino. Pela frestinha da portinhola dá para ver o monóculo dele brilhando de felicidade."},
  {"when":{"flag":"altar-ativo"},"text":"O doutor Vogt anda em volta do sino como noivo em porta de igreja, consultando o relógio e olhando para a rampa, à espera de Berlim."},
  {"text":"Um homem magro de óculos redondos, jaleco branco por cima da farda preta da SS e um bigodinho que ele deve achar elegante. Fala alto, gesticula muito e ainda não olhou direito para mim. Para ele, um tenente é um móvel."}],False,label="Vogt")
item("krause","o Krause",["krause","barbudo","comandante","capitao","oficial de marinha","kapitanleutnant"],"torre",
 "Kapitänleutnant Krause, comandante do submarino: barba ruiva, olho cansado, farda de marinha manchada de óleo. Tem cara de quem queria estar em casa, em Kiel, e não numa caverna com um maluco da SS.",False,label="Krause")
# --- Câmara
item("esfera","a esfera",["esfera","ancora","cristal","bola","faisca","concha","anker"],"camara",
 [{"when":{"flag":"vogt-no-sino"},"text":"A esfera de cristal está carregada como para-raios em dia de temporal: raios azuis correm dela pelos cabos até o sino. Encostar a mão nisso agora, assim, sem nada, é virar torresmo."},
  {"when":{"flag":"altar-ativo"},"text":"A esfera de cristal escuro flutua solta sobre o altar, livre da concha. A faísca azul lá dentro pisca devagar. Os cabos dos alemães estão presos em volta dela com garras de cobre."},
  {"text":"Uma esfera de cristal escuro do tamanho de uma melancia, presa dentro de uma concha de pedra fechada como uma ostra. A faísca azul lá dentro pisca devagar, como um coração. A concha não tem fresta nem para unha."}],False,label="esfera")
item("altar","o altar",["altar","encaixe","buraco"],"camara",
 [{"when":{"flag":"altar-ativo"},"text":"O altar de pedra, com o peso de papel encaixado na frente. As estrelas das paredes continuam acesas."},
  {"text":"Um altar de pedra lisa. Na frente, um encaixe redondo e raso, do tamanho de um punho, com um risco em cima, como quem marca a posição certa."}],False,label="altar")
item("estrelas","as estrelas",["estrelas","paredes","teto"],"camara","As paredes estão cobertas de estrelas entalhadas, ligadas por linhas. Um mapa do céu. Ou de um caminho.",False,clickable=False)

R=[]
def rule(**kw): R.append(kw)
# ---------- Praia
rule(id="soltar-malote",verb=["usar","mover","empurrar"],object="helice",**{"with":"asa"},when={"not":{"flag":"malote-livre"}},else_="O malote já está comigo. A asa pode descansar.",
 text=T("""Enfio a pá da hélice debaixo da asa, apoio num pedaço de longarina e jogo o corpo todo. A asa range, sobe um palmo, e eu puxo o malote com o pé antes que ela desabe de novo. Patrimônio da União resgatado. A hélice ficou entalada lá embaixo. Descanse em paz."""),
 do=[{"set":{"malote-livre":True}},{"consume":"helice"},{"take":"malote"}])
rule(id="soltar-malote-2",verb=["usar","mover","empurrar"],object="helice",**{"with":"malote-preso"},when={"not":{"flag":"malote-livre"}},
 text=T("""Enfio a pá da hélice debaixo da asa, apoio num pedaço de longarina e jogo o corpo todo. A asa range, sobe um palmo, e eu puxo o malote com o pé antes que ela desabe de novo. Patrimônio da União resgatado. A hélice ficou entalada lá embaixo. Descanse em paz."""),
 do=[{"set":{"malote-livre":True}},{"consume":"helice"},{"take":"malote"}])
HERNIA=T("""Puxo, empurro, faço força com as costas e quase faço outra coisa também. A asa não se mexe; o malote estica e fica. Cem quilos de madeira e azar. Com a mão não vai; precisava de alguma coisa comprida e dura para fazer de alavanca.""")
rule(id="malote-preso",verb=["pegar","puxar","mover","empurrar","abrir"],object=["malote-preso","asa"],text=HERNIA,ok=False)
rule(id="abrir-malote",verb=["abrir","examinar","usar"],object="malote",when={"not":{"flag":"malote-aberto"}},
 text=P("""Abro o malote em cima de uma pedra. A água entrou pelo rasgo da alça e a maior parte da correspondência virou papa. Sobrou uma carta inteira, uma encomenda embrulhada em papel pardo, o carimbo da agência e a almofada de tinta. Guardo tudo.""",
  """O malote em si é bom: lona grossa por fora e forro de borracha por dentro, para aguentar chuva amazônica. Também guardo. O Correio desconta do soldo o malote perdido."""),
 do=[{"set":{"malote-aberto":True}},{"take":"carta"},{"take":"encomenda"},{"take":"carimbo"},{"take":"almofada"}])
rule(id="comer-charque",verb=["comer"],object="charque",text="Agora não. Sem farinha e sem água, isso me mata de sede antes dos alemães.",ok=False)
# ---------- Farol: porta e faroleiro
rule(id="carta-porta",verb=["usar","dar","colocar"],object="carta",**{"with":["porta-farol","faroleiro"]},at="farol",when={"not":{"flag":"farol-aberto"}},
 text=P("""Passo a carta por baixo da porta, pela fresta. Silêncio. Do outro lado, um fósforo acende. Depois, um soluço que o velho disfarça muito mal de tosse.""",
  """— É a letra da Rosinha...""",
  """A tranca corre, a porta abre, e aparece um velho magro de camiseta regata, bigode de vassoura e uma espingarda de caça que não deve atirar desde a Revolução de 30.""",
  """— Entra, menino. Entra antes que eles vejam. Benedito Pinheiro, seu criado. Desculpa a recepção; faz três semanas que a ilha é dos alemães."""),
 do=[{"set":{"farol-aberto":True}},{"consume":"carta"}])
CLOSED_TALK=[
 {"when":{"flag":"falou-faroleiro"},"text":T("""— Seu Benedito, eu sou do correio, juro por Deus! / — Então cadê a minha carta? — responde a voz, sem abrir.""").replace(' / ','\n\n')},
 {"text":P("""— Ô de casa! Correio! — grito.""",
  """Lá de dentro, uma voz de velho, rouca de cigarro de palha: — Correio o diabo! Faz três semanas que ninguém do correio põe o pé aqui, e agora que a ilha está cheia de alemão aparece um correio? Vai embora, boche. Eu tenho espingarda e pouca paciência.""",
  """— Eu sou brasileiro, homem! Sargento Juvenal Ferraz, Correio Aéreo Nacional!""",
  """— Qualquer alemão decora um nome. Se é do correio, cadê a minha carta?""")}]
rule(id="falar-faroleiro-fechado",verb=["falar","quebrar","abrir","empurrar","puxar"],object=["faroleiro","porta-farol"],at="farol",when={"not":{"flag":"farol-aberto"}},
 text=CLOSED_TALK,do=[{"set":{"falou-faroleiro":True}}])
BENE=[
 P("""— Os alemães chegaram faz três semanas — conta Seu Bené, servindo um café que é mais borra que café. — Um submarino, menino. Entrou na enseada do norte de noite, e no outro dia já tinha cerca, cachorro e soldado. Vieram aqui, pregaram aquele papel na minha porta e mandaram apagar o farol. Desde então os navios passam no escuro e eu fico rezando para não ter naufrágio na minha conta."""),
 P("""— Eles não vieram por causa da guerra, não — diz o velho, baixando a voz. — Toda noite vão da base para o leste, pela mata, com caixote e cabo elétrico. Vão para as ruínas. Tem um templo velho no meio da ilha, dos índios de antes dos índios. Ninguém da Capitania sabe; eu sei porque o meu avô sabia.""",
  """— E o que tem lá?""",
  """— Meu avô dizia que lá desceu gente do céu, muito antes de Cabral. Gente de olho grande, que ensinou os índios a rezar. Rezar com cruz, menino. Mil anos antes do primeiro padre. Eu nunca acreditei. Agora tem um submarino alemão acreditando por mim."""),
 P("""— Para passar daquela cerca você vai precisar de mais que coragem — resmunga Seu Bené. — Tem um guarda no portão e um cachorro amarrado lá perto do varal. Coitado do bicho: os alemães comem chucrute de lata e dão a lata para ele. E o guarda pede papel para tudo, até para ir no mato. Alemão é bicho que vive de papel carimbado.""")]
for i,t in enumerate(BENE):
    rule(id=f"bene-{i}",verb=["falar"],object="faroleiro",at="farol",when=[{"flag":"farol-aberto"},{"flag":"conversa-bene","is":i}],text=t,do=[{"set":{"conversa-bene":min(i+1,3)}}])
rule(id="bene-fim",verb=["falar"],object="faroleiro",at="farol",when={"flag":"farol-aberto"},
 text=[{"when":{"flag":"portao-aberto"},"text":"— Você passou da cerca? Vestido de alemão? — O velho ri pela primeira vez. — Vai, menino. Faz o que o seu avô faria. E traz a minha ilha de volta."},
  {"text":"— Eu já disse o que sei, menino: cerca, guarda, cachorro com fome, e um povo que vive de papel carimbado. O resto é com você e com São Cristóvão. — E aponta para um dos onze santinhos na parede."}])
rule(id="encomenda-bene",verb=["dar","usar"],object="encomenda",**{"with":"faroleiro"},at="farol",when={"flag":"farol-aberto"},
 text=P("""Entrego a encomenda. Seu Bené rasga o papel pardo com uma pressa de menino: uma garrafa de cachaça de Abaetetuba e um bilhete: 'Pai, pro senhor não sentir frio. Rosinha.' Faz trinta e dois graus na sombra. A Rosinha conhece o pai.""",
  """Ele toma um gole no gargalo, fecha o olho, e me estende a garrafa. — Leva o resto, menino. Você vai precisar mais do que eu."""),
 do=[{"consume":"encomenda"},{"take":"cachaca"}])
rule(id="abrir-encomenda",verb=["abrir","usar","quebrar"],object="encomenda",
 text=P("""Que me perdoe o Regulamento Postal. Rasgo o papel pardo: uma garrafa de cachaça de Abaetetuba, com um bilhete: 'Pai, pro senhor não sentir frio. Rosinha.' Faz trinta e dois graus na sombra. A Rosinha conhece o pai."""),
 do=[{"consume":"encomenda"},{"take":"cachaca"}])
rule(id="encomenda-fechado",verb=["dar","usar","colocar"],object="encomenda",**{"with":["faroleiro","porta-farol"]},at="farol",
 text="Pela fresta da porta só passa coisa fina, e garrafa não é coisa fina. Além disso, o velho lá dentro não quer coisa, quer prova.",ok=False)
rule(id="bene-coisas",verb=["dar","usar","colocar"],object=["charque","cachaca","aviso","passe","carimbo","almofada","malote","telegrama","pedra","uniforme","lamina","caderno"],**{"with":["faroleiro","porta-farol"]},at="farol",
 text=[{"when":{"not":{"flag":"farol-aberto"}},"text":"Pela fresta da porta só passa coisa fina. E o velho lá dentro não quer coisa, quer prova."},
  {"text":"Seu Bené olha, coça o bigode e devolve. — Guarda isso, menino. Eu já tenho tudo de que preciso: café, espingarda e onze santos."}],ok=False)
rule(id="pegar-espingarda",verb=["pegar"],object="faroleiro",at="farol",text="Pegar o faroleiro? Ele tem uma espingarda e eu tenho amor à vida.",ok=False)
# ---------- Carimbo, almofada, cachaça
rule(id="molhar-almofada",verb=["usar","colocar"],object="cachaca",**{"with":"almofada"},when={"not":{"flag":"almofada-molhada"}},else_="A almofada já está molhadinha. Mais que isso, vira poça.",
 text=T("""Pingo um tanto de cachaça na almofada e esfrego com o dedo. O álcool dissolve a crosta, e a tinta roxa volta à vida, cheirando a alambique. Do resto da garrafa, tomo um gole pela coragem e ofereço o último ao mangue, que também é filho de Deus."""),
 do=[{"set":{"almofada-molhada":True}},{"consume":"cachaca"}])
rule(id="beber-cachaca",verb=["beber"],object="cachaca",text="Um gole só, pela coragem. Desce queimando e sobe agradecendo. Mais que isso e eu tento invadir a base cantando.",ok=False)
rule(id="carimbo-almofada",verb=["usar","colocar"],object="carimbo",**{"with":"almofada"},
 text=[{"when":{"flag":"almofada-molhada"},"text":"Molho o carimbo na almofada. Fica roxinho, pronto para trabalhar. Agora falta um papel que mereça."},
  {"text":"Esfrego o carimbo na almofada e ele sai tão seco quanto entrou. A tinta ali é crosta. Precisava de um líquido que dissolvesse isso; água só faz lama."}],ok=False)
CARIMBAR=T("""Encosto o carimbo na almofada e desço no quadradinho vazio do aviso com a força de quem carimba envelope há seis anos. PAM. 'DESTINATÁRIO DESCONHECIDO', em roxo, com asinhas e tudo. Do lado da assinatura do Krause, parece documento do Reich. Parece até documento do Vaticano.""")
SECO="Bato o carimbo no papel. Nada: a almofada está mais seca que o meu soldo. Fica só uma marquinha funda, que não convence nem a mim."
rule(id="carimbar-aviso",verb=["usar","carimbar"],object="carimbo",**{"with":"aviso"},when=[{"has":"almofada"},{"flag":"almofada-molhada"}],
 else_=[{"when":{"not":{"has":"almofada"}},"text":"Carimbo sem almofada é só um pedaço de pau com borracha."},{"text":SECO}],
 text=CARIMBAR,do=[{"consume":"aviso"},{"take":"passe"}])
rule(id="carimbar-aviso-2",verb=["carimbar"],object="aviso",when=[{"has":"carimbo"},{"has":"almofada"},{"flag":"almofada-molhada"}],
 else_=[{"when":{"not":{"has":"carimbo"}},"text":"Carimbar com o quê? Com o dedão?"},{"when":{"not":{"has":"almofada"}},"text":"Carimbo sem almofada é só um pedaço de pau com borracha."},{"text":SECO}],
 text=CARIMBAR,do=[{"consume":"aviso"},{"take":"passe"}])
rule(id="carimbar-telegrama",verb=["usar","carimbar"],object="carimbo",**{"with":"telegrama"},text="Carimbar o telegrama? Não. Esse papel não precisa de mais nada; se precisar de alguma coisa, é de menos.",ok=False)
rule(id="carimbar-passe",verb=["usar","carimbar"],object="carimbo",**{"with":"passe"},text="Já está carimbado. Dois carimbos é coisa de repartição desesperada.",ok=False)
rule(id="carimbar-outros",verb=["usar","carimbar"],object="carimbo",**{"with":["carta","encomenda","caderno","mapa"]},text="Carimbar isso não ajuda ninguém. Carimbo é coisa séria: só em papel oficial.",ok=False)
# ---------- Enseada
rule(id="pegar-uniforme-cao",verb=["pegar"],object="uniforme",when={"flag":"cao-alimentado"},
 else_=T("""Dou dois passos em direção ao varal e o cachorro levanta: avança até o fim da corrente e para a um palmo da minha canela, mostrando dentes que não veem comida de verdade faz tempo. Recuo. A canela é minha e eu tenho apego a ela."""),
 text="Enquanto o cachorro se ocupa do charque, puxo o uniforme do varal, quepe junto. Ninguém vê: a lavanderia esconde o varal do portão.",do=[{"take":"uniforme"}])
CAO=T("""Jogo o pacote de charque. O cachorro cheira, me olha com uma desconfiança muito alemã, e depois cai de boca como quem descobre o Brasil. Pronto: agora ele é patriota.""")
rule(id="alimentar-cao",verb=["dar","usar","jogar"],object="charque",**{"with":"cachorro"},when={"not":{"flag":"cao-alimentado"}},text=CAO,do=[{"consume":"charque"},{"set":{"cao-alimentado":True}}])
rule(id="falar-cao",verb=["falar","tocar","pegar"],object="cachorro",
 text=[{"when":{"flag":"cao-alimentado"},"text":"Faço um carinho na barriga dele. Ele rosna dormindo, mas é rosnado de quem está sonhando com Pelotas."},{"text":"— Bom garoto... — tento. Ele não acha. Me mostra os dentes até eu desistir. Parece com fome, mais do que bravo."}],ok=False)
VESTIR=P("""Atrás de uma moita, visto a farda. A calça sobra, o dólmã sobra, aperto o cinto no último furo e enfio o quepe até as orelhas. No bolso do dólmã tem uma lâmina de barbear Gillette, embrulhada em papel; guardo.""",
 """Agora sou o Leutnant Ferraz, da Kriegsmarine. Que Deus me perdoe, e o Getúlio também.""")
rule(id="vestir",verb=["vestir","usar"],object="uniforme",text=VESTIR,do=[{"consume":"uniforme"},{"set":{"fardado":True}},{"take":"lamina"}])
GUARDA_HALT=T("""Mal ponho a cara fora do mato e o guarda levanta o fuzil: — HALT! Mergulho de volta na moita. Com farda do Correio e cara de brasileiro, desse guarda eu não chego perto.""")
rule(id="passe-guarda",verb=["dar","usar"],object="passe",**{"with":["guarda"]},at="enseada",when={"flag":"fardado"},else_=GUARDA_HALT,
 text=P("""Entrego o aviso carimbado. O guarda lê a assinatura do Krause, depois vê o carimbo roxo, as asinhas, as letras que não entende, e se enche de respeito.""",
  """— DES-TI-NA-TÁ-RIO... DES-CO-NHE-CI-DO — soletra, impressionado.""",
  """— Jawohl, Herr Leutnant! Abre o portão e bate continência. Eu também bato. Uma continência perfeita, do Exército Brasileiro."""),
 do=[{"consume":"passe"},{"set":{"portao-aberto":True}}])
rule(id="aviso-guarda",verb=["dar","usar"],object="aviso",**{"with":"guarda"},at="enseada",
 text=[{"when":{"not":{"flag":"fardado"}},"text":GUARDA_HALT},{"text":P("""Entrego o aviso do farol. O guarda lê, reconhece a assinatura do Krause, endireita as costas... e bate o dedo no quadradinho vazio do canto.""",
  """— Kein Stempel, Herr Leutnant.""",
  """Me devolve o papel com cara de pena. Stempel eu não sei o que é, mas pelo dedo dele no quadradinho, deve ser carimbo. Alemão: o único povo do mundo que pede carimbo até para invadir país dos outros.""")}],ok=False)
rule(id="falar-guarda",verb=["falar"],object="guarda",at="enseada",
 text=[{"when":{"flag":"portao-aberto"},"text":"— Alles gut? — arrisco. — Jawohl, Herr Leutnant! — E bate continência. Esse homem me ama."},
  {"when":{"flag":"fardado"},"text":"Chego no portão de peito estufado. — Guten Tag — digo, e esgoto o meu alemão. O guarda bate continência, responde uma frase comprida que termina em 'Papiere?' e estende a mão."},
  {"text":GUARDA_HALT}],ok=False)
rule(id="guarda-coisas",verb=["dar"],object=["charque","cachaca","carimbo","almofada","carta","encomenda","malote","lamina"],**{"with":"guarda"},at="enseada",
 text=[{"when":{"flag":"fardado"},"text":"O guarda olha a oferta, olha para mim, e repete, paciente como um padre: — Papiere, Herr Leutnant."},{"text":GUARDA_HALT}],ok=False)
rule(id="charque-guarda",verb=["dar","usar","jogar"],object="charque",**{"with":"guarda"},at="enseada",text="Dar a minha única carne para o inimigo? O cachorro dele merece mais.",ok=False)
# ---------- Base
rule(id="entrar-submarino",verb=["abrir","usar","empurrar","puxar","pegar"],object=["submarino","hidroaviao"],text="Não. Avião eu já perdi um hoje, e submarino eu não sei nem por onde se entra. Prefiro a guerra a pé.",ok=False)
rule(id="acordar-marinheiro",verb=["falar","acordar","empurrar","tocar"],object=["marinheiro","operador"],text="Acordar o único alemão que dorme em serviço? Seria crime contra duas pátrias. Deixo dormir.",ok=False)
rule(id="radio-usar",verb=["usar","ligar","empurrar","abrir"],object="radio",text="Mexer num rádio militar alemão ao lado do operador? Se ele acorda, eu viro a mensagem. Fico só com o que já saiu da máquina.",ok=False)
# ---------- Telegrama e lâmina
CORTE=T("""Com a Gillette do dólmã, recorto fora a palavra NICHT, com a precisão de quem passou seis anos abrindo envelope sem rasgar selo. Emendo as duas pontas com um pingo de cuspe e aliso daqui, aliso dali. Agora o papel diz: SPRUNG GENEHMIGT. Não sei o que é Sprung, mas sem o 'não' na frente, qualquer coisa melhora.""")
rule(id="cortar-telegrama",verb=["usar","cortar"],object="lamina",**{"with":"telegrama"},when={"not":{"flag":"telegrama-cortado"}},else_="Já cortei o que tinha de cortar. Mais um pouco e o telegrama vira confete.",text=CORTE,do=[{"set":{"telegrama-cortado":True}}])
rule(id="cortar-telegrama-2",verb=["cortar"],object="telegrama",when=[{"has":"lamina"},{"not":{"flag":"telegrama-cortado"}}],
 else_=[{"when":{"flag":"telegrama-cortado"},"text":"Já cortei o que tinha de cortar."},{"text":"Cortar com o quê? Com o dente eu rasgo, não recorto."}],text=CORTE,do=[{"set":{"telegrama-cortado":True}}])
rule(id="rasgar-telegrama",verb=["quebrar"],object="telegrama",text="Rasgar tudo? Não. Esse papel ainda pode ser útil, se perder uma palavra só.",ok=False)
rule(id="lamina-outros",verb=["usar","cortar"],object="lamina",**{"with":["aviso","passe","carta","caderno","mapa","uniforme","malote"]},text="Cortar isso? Não ajuda. A Gillette merece um papel melhor.",ok=False)
# ---------- Pedra gêmea
GIRAR_VERBS=["girar","usar","empurrar","puxar","mover","tocar"]
rule(id="pedra-camara",verb=["usar"],object="pedra",at="camara",text="Girar a pedra aqui? O encaixe na frente do altar está me olhando com uma cara...",ok=False)
for i in range(4):
    n=(i+1)%4
    if n==3:
        rule(id=f"girar-{i}-torre",verb=GIRAR_VERBS,object="pedra",at="torre",when=[{"flag":"face","is":i},{"not":{"flag":"porta-aberta"}}],
         text=P(f"""Giro o peso de papel no bolso, um quarto de volta. Na porta, o disco de pedra estala e gira junto, sozinho, igualzinho, até mostrar a cruz em cima.""",
          """Um estalo fundo sacode a torre inteira. A porta redonda afunda no chão com um ronco de pedra contra pedra, e da câmara do fundo sai um vento frio que cheira a igreja velha.""",
          """O doutor da SS solta um grito de alegria e sai correndo lá para dentro: — Endlich! ENDLICH! O barbudo fica. Me olha. Acende um cigarro.""",
          """— Bom trabalho, Leutnant — diz, num português de porto de Santos. — Seja lá quem o senhor for."""),
         do=[{"set":{"face":n,"porta-aberta":True}},{"move":{"vogt":"camara"}}])
        rule(id=f"girar-{i}",verb=GIRAR_VERBS,object="pedra",when=[{"flag":"face","is":i},{"not":{"flag":"porta-aberta"}}],
         text=P("""Giro o peso de papel um quarto de volta. Agora o desenho de cima é a cruz. A pedra esquenta na minha mão, de repente, quase queimando, e um tremor fundo passa debaixo dos meus pés, vindo do meio da ilha. Depois, nada. Só um passarinho reclamando."""),
         do=[{"set":{"face":n,"porta-aberta":True}},{"move":{"vogt":"camara"}}])
    else:
        rule(id=f"girar-{i}-torre",verb=GIRAR_VERBS,object="pedra",at="torre",when=[{"flag":"face","is":i},{"not":{"flag":"porta-aberta"}}],
         text=T(f"""Giro o peso de papel no bolso, um quarto de volta. Na porta, o disco de pedra estala e gira junto, sozinho, igualzinho, até mostrar {FACES[n]} em cima. O doutor da SS dá um pulo para trás. O barbudo arregala o olho e depois olha para mim, devagar. A porta continua fechada."""),
         do=[{"set":{"face":n}}])
        rule(id=f"girar-{i}",verb=GIRAR_VERBS,object="pedra",when=[{"flag":"face","is":i},{"not":{"flag":"porta-aberta"}}],
         text=T(f"""Giro o peso de papel um quarto de volta. Agora o desenho de cima é {FACES[n]}. A pedra fica morna na minha mão por um instante, como se alguém, muito longe, tivesse sentido."""),
         do=[{"set":{"face":n}}])
rule(id="pedra-ja-aberta",verb=GIRAR_VERBS,object="pedra",text="Giro a pedra. Ela gira solta e morna. Lá embaixo, a porta redonda já afundou e não sobe mais.",ok=False)
rule(id="disco-mao",verb=["girar","empurrar","puxar","mover","tocar","abrir","usar","quebrar"],object="disco",at="torre",
 text=[{"when":{"flag":"porta-aberta"},"text":"A porta já afundou no chão. Não tem mais o que girar."},{"text":"Empurro o disco com as duas mãos. Não mexe um milímetro: parece preso a alguma coisa muito longe daqui. O doutor nem olha: — Zwecklos, Leutnant. O barbudo traduz, entediado: — Inútil. Já tentaram com macaco hidráulico."}],ok=False)
rule(id="pedra-disco",verb=["usar","colocar"],object="pedra",**{"with":"disco"},at="torre",
 text=[{"when":{"flag":"porta-aberta"},"text":"A porta já afundou. A pedra agora não tem porta para conversar."},{"text":"Encosto o peso de papel no disco da porta. São idênticos, até no risquinho. Não tem encaixe para um no outro, mas a pedra vibra na minha mão, como bicho que reconhece o dono. Parece que uma não precisa tocar na outra."}],ok=False)
# ---------- Torre: Vogt e Krause
rule(id="falar-vogt",verb=["falar"],object="vogt",
 text=[{"when":{"flag":"vogt-no-sino"},"text":"Bato na portinhola do sino. Lá de dentro, Vogt responde com uma risada abafada e um 'Auf Wiedersehen!'."},
  {"when":{"flag":"altar-ativo"},"text":"— Leutnant! — Vogt me pega pelo braço. — Wo bleibt Berlin? Ohne Genehmigung springe ich nicht! O Krause, lá do canto: — O doutor não pula sem a bênção por escrito de Berlim. Ele tem medo de tudo, menos de papel."},
  {"when":{"flag":"porta-aberta"},"text":"Vogt nem me ouve. Rodeia a concha de pedra lá na câmara, apalpando e xingando: — Verschlossen! Alles verschlossen!"},
  {"text":"— Leutnant! — grita o doutor, sem nem olhar direito para mim. — Wo ist der Funker mit der Antwort aus Berlin? Und diese verdammte Tür! O barbudo traduz, com prazer: — O doutor Vogt quer saber do telegrama de Berlim. E xinga a porta. Ele xinga muito a porta."}],ok=False)
KR=[
 P("""— Kapitänleutnant Krause — diz o barbudo, sem estender a mão. — Passei dois anos num cargueiro em Santos antes da guerra; daí o português. O senhor não é da minha tripulação, Leutnant. Eu conheço os meus trinta e oito homens, inclusive pelo ronco. Mas o senhor também não é da SS, e isso, hoje, já é uma recomendação."""),
 P("""— O doutor acredita que atrás daquela porta tem uma âncora — Krause diz âncora como quem diz unicórnio. — Uma coisa deixada por viajantes do tempo, que deixaria o sino dele saltar para o futuro e voltar de lá com armas que ainda não existem. Berlim mandou um submarino inteiro atrás disso. O meu. Para uma ilha onde nem o Diabo tem endereço.""",
  """— E por que ele não salta logo?""",
  """— Porque o doutor não faz nada sem autorização por escrito de Berlim. Pediu ontem pelo rádio. Desde então, olha para aquela rampa como noiva olha para a porta da igreja."""),
 P("""Krause baixa a voz. — Se esse sino funcionar, Leutnant, a guerra acaba do jeito errado. Se não funcionar, eu levo o meu submarino para casa. Eu prefiro levar o meu submarino para casa. Faça o que tiver de fazer. Eu sou da marinha: não vi nada, não ouvi nada e não sei ler português.""")]
for i,t in enumerate(KR):
    rule(id=f"krause-{i}",verb=["falar"],object="krause",when={"flag":"conversa-krause","is":i},text=t,do=[{"set":{"conversa-krause":i+1}}])
rule(id="krause-fim",verb=["falar"],object="krause",
 text=[{"when":{"flag":"vogt-no-sino"},"text":"Krause nem se vira. — Estou muito ocupado olhando esta parede, Leutnant. É uma parede interessantíssima."},
  {"when":{"flag":"altar-ativo"},"text":"— Agora só falta Berlim — diz Krause, e sopra a fumaça para o teto. — E Berlim, graças a Deus, é lenta."},
  {"text":"— Eu já disse demais, Leutnant. Na marinha, a gente aprende a calar a boca e a deixar os outros fazerem besteira em paz."}],ok=False)
TEL_OK=P("""Entrego o telegrama a Vogt e bato continência. Ele lê, lê de novo, e nem repara na emenda no meio: só vê SPRUNG e GENEHMIGT. Fica vermelho de felicidade.""",
 """— Genehmigt! GENEHMIGT!""",
 """Abraça o Krause, que aguenta como quem aguenta temporal, e se enfia pela portinhola do sino. A porta bate. O zumbido sobe, vira um uivo, o chão treme, e os cabos que correm para a câmara do fundo ficam azuis.""",
 """O Krause olha para mim, olha para a câmara, e depois, com muita calma, vira de costas e vai estudar uma parede.""")
rule(id="telegrama-vogt",verb=["dar","usar"],object="telegrama",**{"with":"vogt"},when=[{"flag":"telegrama-cortado"},{"flag":"altar-ativo"},{"not":{"flag":"vogt-no-sino"}}],
 else_=[{"when":{"flag":"vogt-no-sino"},"text":"O doutor já está dentro do sino, de malas prontas."},
  {"when":{"not":{"flag":"telegrama-cortado"}},"text":"Vogt arranca o telegrama da minha mão, lê e fica roxo. — NICHT GENEHMIGT?! — Amassa, desamassa, lê de novo e me devolve como se a culpa fosse minha. — Warten! WARTEN! O Krause traduz: — Berlim mandou esperar. O doutor detesta esperar. Ainda bem."},
  {"text":"— Später, Leutnant! — Vogt nem pega o papel. — Erst die Kammer! O Krause traduz: — Primeiro ele quer abrir aquela coisa lá dentro. Depois, Berlim."}],
 text=TEL_OK,do=[{"consume":"telegrama"},{"set":{"vogt-no-sino":True}},{"move":{"vogt":"torre"}}])
rule(id="telegrama-krause",verb=["dar","usar"],object="telegrama",**{"with":"krause"},text="Krause lê e devolve. — Isso é para o doutor, Leutnant. Eu só sou o motorista.",ok=False)
rule(id="coisas-vogt",verb=["dar"],object=["passe","aviso","caderno","carimbo","almofada","malote","lamina","pedra","carta","charque","cachaca","encomenda"],**{"with":["vogt","krause"]},
 text="Ninguém aqui quer isso. O doutor só quer saber de Berlim, e o Krause só quer saber de casa.",ok=False)
rule(id="sino-entrar",verb=["abrir","usar","empurrar","puxar","quebrar"],object="sino",text=[{"when":{"flag":"vogt-no-sino"},"text":"A portinhola está trancada por dentro e o sino uiva. Melhor não chegar perto."},{"text":"Entrar numa máquina nazista que ninguém sabe para onde vai? Não, obrigado. Já bastou o Waco."}],ok=False)
# ---------- Câmara: altar, holograma, âncora
TOME=P("""Encaixo o peso de papel no altar. Serve como se tivesse sido feito para isso, e foi. A pedra afunda, as estrelas das paredes acendem uma a uma, e no ar, na frente do altar, aparece uma figura de luz.""",
 """É um homenzinho cinzento, da minha altura até o peito, de cabeça grande e olhos pretos enormes. Igualzinho aos que o povo do interior jura que vê no meio do pasto. Só que este está de batina preta, com um crucifixo no peito. Ele fala, e a voz sai em português, com a música da missa:""",
 """— Paz e bem, irmão de qualquer tempo. Sou o irmão Tomé, da Companhia de Jesus, Província de Marte. Se você me vê, é porque trouxe a pedra irmã, e só quem entende a cruz traz a pedra irmã. Escute, que o tempo é curto, e disso eu entendo.""",
 """— Nós não somos de outro mundo. Somos seus netos. Os homens foram morar em Marte e, para aguentar aquele céu, mudaram os próprios filhos até eles ficarem assim, pequenos e de olho grande. Depois vieram as guerras na Terra, e os de Marte foram esquecidos e tratados como gente de segunda. Só a Igreja insistiu que tínhamos alma. Os padres foram até nós, e nós ficamos com eles.""",
 """— Quando a Terra se acabou em guerra e miséria, foi Marte que aprendeu a voltar no tempo. Só para trás, e às cegas. Para voltar para a frente é preciso uma âncora: uma partícula cuja irmã gêmea ficou no futuro. Uma chama a outra, como esta pedra chama a da porta. Fomos deixando âncoras pelo caminho, de século em século, tentando consertar o que vai dar errado. Por caridade. Só por isso.""",
 """— Esta âncora é um caminho de volta para casa. Nas mãos erradas, é um caminho para levar a guerra até o fim do mundo. Proteja-a. E lembre: sem âncora, quem salta no tempo só cai para trás, no escuro, e ninguém sabe onde.""",
 """A figura faz o sinal da cruz, sorri com uma boca pequena demais e apaga. A concha de pedra em volta da esfera se abre como uma flor.""",
 """O doutor Vogt, que assistiu a tudo de boca aberta, não entendeu uma palavra de português. Entendeu a concha abrindo. — Wunderbar! — Sai gritando, prende os cabos do sino na base do altar com garras de cobre e volta correndo lá para fora, para o sino. — Jetzt fehlt nur Berlin! Da porta, o Krause traduz, sem ânimo: — Agora só falta Berlim.""")
rule(id="altar",verb=["usar","colocar"],object="pedra",**{"with":"altar"},at="camara",text=TOME,do=[{"consume":"pedra"},{"set":{"altar-ativo":True}},{"move":{"vogt":"torre"}}])
rule(id="esfera-sem-malote",verb=["pegar","puxar","tocar","mover","empurrar","usar","abrir"],object="esfera",
 text=[{"when":{"flag":"vogt-no-sino"},"text":"Encosto a mão na esfera e um choque azul me joga sentado no chão, com o cabelo em pé e gosto de moeda na boca. O cristal está carregado como para-raios. Com a mão nua, não; precisava de alguma coisa que não deixasse a eletricidade passar."},
  {"when":{"flag":"altar-ativo"},"text":"Estico a mão para a esfera e o Vogt berra lá de fora: — FINGER WEG, Leutnant! Recolho a mão. Se eu tirar isso agora, o doutor só arranja outro jeito, ou me fuzila, nessa ordem. Melhor esperar ele estar ocupado."},
  {"text":"A esfera está dentro de uma concha de pedra fechada. Não tem fresta nem para unha. O doutor, aliás, já tentou com unha, régua e palavrão."}],ok=False)
rule(id="malote-esfera",verb=["usar","colocar","pegar"],object="malote",**{"with":"esfera"},at="camara",when={"flag":"vogt-no-sino"},
 else_=[{"when":{"flag":"altar-ativo"},"text":"Abro o malote perto da esfera e o Vogt berra lá de fora: — FINGER WEG, Leutnant! Fecho o malote e faço cara de quem estava só arejando a lona."},
  {"text":"A esfera está presa numa concha de pedra fechada. Não entra nem em malote nem em reza."}],
 text="Agora ou nunca.",do=[{"end":"destinatario-desconhecido"}])
rule(id="cabos-camara",verb=["puxar","pegar","desligar","usar","tocar","quebrar"],object="cabos",text="Os cabos estão firmes e são grossos como cobra. Arrancar à unha não dá.",ok=False)

endings={"destinatario-desconhecido":{"title":"DESTINATÁRIO DESCONHECIDO","art":"final","text":P(
"""Enfio o braço no malote até o ombro, como se fosse uma luva, e agarro a esfera pela lona. O choque bate na borracha e não passa. Puxo. As garras de cobre se soltam com um estalo, os cabos chicoteiam no chão, e lá fora o uivo do sino muda de nota, como disco de vitrola na rotação errada.""",
"""Depois vem um PLOC enorme. E um silêncio maior ainda.""",
"""Subo correndo para a sala de fora. No lugar do sino tem um círculo de chão limpo e liso, ainda quente. Nem sino, nem doutor. Sem âncora, quem salta no tempo cai para trás, no escuro. Onde o doutor Vogt foi parar, ninguém sabe. Eu torço por um pântano cheio de bicho de dente grande.""",
"""O Kapitänleutnant Krause apaga o cigarro, olha para o círculo vazio e suspira: — Eu não vi nada, Leutnant. E agora vou levar o meu submarino para casa, antes que Berlim pergunte.""",
"""Três dias depois, um caça-minas da Marinha do Brasil entra na baía, chamado pelo farol da Ilha Camaleão, aceso de novo pela primeira vez em um mês. Os alemães já tinham ido embora. Seu Bené jura que viu o submarino passar de madrugada, todo apagado, com um barbudo acenando lá da torre.""",
"""No relatório, escrevi que fui abatido, que sobrevivi e que entreguei a correspondência. É tudo verdade.""",
"""A esfera, essa eu guardei. Está no malote, lacrado, com um carimbo roxo por cima: DESTINATÁRIO DESCONHECIDO. Ela pisca devagar, como um coração. Ontem à noite, pela primeira vez, piscou mais rápido. Como se alguém, muito longe, em algum outro tempo, estivesse chamando.""",
"""Acho que vou ter de entregar.""",
"""(Baseado numa história de Gustavo.)""")}}

def A(id,scene,role): return {"file":f"art/{id}.png","width":320,"height":200,"status":"final","scene":scene,"role":role}
art={"queda":A("queda","intro","abertura: o Waco abatido"),"praia":A("praia","praia","cena"),"mata":A("mata","mata","cena"),
 "farol":A("farol","farol","cena"),"enseada":A("enseada","enseada","cena"),"base":A("base","base","cena"),
 "barracao":A("barracao","barracao","cena"),"templo":A("templo","templo","cena"),"torre":A("torre","torre","cena"),
 "camara":A("camara","camara","cena"),"final":A("final","final","final exclusivo")}

# Pós-processamento: else_ -> else; listas em with viram regras separadas; ok=False marca resposta sem sucesso.
R2=[]
for r in R:
    r=dict(r)
    if "else_" in r: r["else"]=r.pop("else_")
    r.pop("_fallthrough",None)
    okf=r.pop("ok",True)
    if okf is False:
        assert "when" not in r and "else" not in r, r["id"]
        # resposta que não muda nada: vira regra com when impossível + else (o motor responde ok:false sem mexer no estado)
        txt=r.pop("text"); r.pop("do",None)
        r["when"]={"flag":"__nunca"}; r["else"]=txt; r["text"]=txt
    w=r.get("with")
    if isinstance(w,list):
        for i,x in enumerate(w):
            r3=dict(r); r3["with"]=x; r3["id"]=f'{r["id"]}-{i}'; R2.append(r3)
    else: R2.append(r)
R=R2
flags["__nunca"]=False

def_={"format":"aw-adventure/1","meta":meta,"intro":intro,"start":{"location":"praia"},"flags":flags,"locations":L,"items":I,
 "rules":R,"endings":endings,"art":art,
 "testing":{"explore":{"drop":False}},
 "ui":{"clearEachTurn":True,"buttons":["olhar","pegar","usar","falar","dar","abrir","empurrar","puxar"]},
 "lexicon":{"verbs":{"vestir":["trajar","disfarcar","fantasiar"],"girar":["rodar","virar","rotacionar"],"cortar":["recortar","aparar"],
   "carimbar":["chancelar"],"jogar":["atirar","arremessar","lancar"],"acordar":["despertar","cutucar"]},"ignore":["bolso","favor"]},
 "messages":{
  "unknownVerb":"Hein? Caí de avião hoje, o meu juízo ainda está voando. Tenta de outro jeito. (AJUDA mostra exemplos.)",
  "unknownNoun":"Não vejo nada disso por aqui. E olha que eu procuro: é a minha profissão achar endereço.",
  "needObject":"O que eu devo {verb}?",
  "taken":"Pego {item}.","alreadyHave":"Já está comigo.",
  "cantTake":"Não sai do lugar. E eu não tenho plano de saúde para hérnia.",
  "dropped":"Largo {item}.","notCarrying":"Não estou com isso.",
  "noExit":"Por ali não tem nada. Nem trilha, nem endereço.",
  "exitBlocked":"Por ali não dá.",
  "where":"Ir para onde? Norte, sul, leste, oeste, entrar, sair, subir, descer...",
  "inventoryEmpty":"Não carrego nada. Nem o soldo, que só sai dia 10.",
  "inventory":"Estou carregando: {list}.",
  "noSpecial":"Nada de especial. Nem tudo nesta ilha é conspiração.",
  "nothingHappens":"Nada acontece. Coerente com a minha carreira militar.",
  "cantUse":"Não sei como usar isso aqui. O Correio não dá curso para isso.",
  "wait":"Espero. O Brasil esperou três anos para entrar na guerra, eu aguento uns minutos.",
  "youSee":"Por aqui: {list}.",
  "ended":"Acabou. Digite REINICIAR se quiser cair de avião de novo.",
  "takenAllNone":"Não tem nada aqui que valha a pena levar.",
  "help":T("""Clique num verbo (OLHAR, PEGAR, USAR, FALAR, DAR, ABRIR, EMPURRAR, PUXAR) e depois numa palavra; USAR e DAR pedem um segundo objeto. Ou escreva em português simples: EXAMINAR ASA, PEGAR CHARQUE, USAR X COM Y, DAR X PARA Y, FALAR COM ALGUÉM, VESTIR, GIRAR, CORTAR, IR NORTE (ou só N), ENTRAR, SUBIR, INVENTÁRIO (ou I). Acento e artigo são opcionais. O jogo salva sozinho."""),
  "fallback":{"falar":"Falo sozinho. Numa ilha dessas, isso nem é sinal de loucura, é falta de opção.",
   "comer":"Agora não. A fome pode esperar a guerra acabar.",
   "quebrar":"Quebrar isso não resolve. Já quebrei um avião hoje, chega.",
   "vestir":"Vestir isso? Não.","girar":"Girar isso não faz nada.","cortar":"Cortar isso não ajuda em nada.",
   "carimbar":"Carimbar o quê? Carimbo é coisa séria, só em papel oficial.",
   "jogar":"Jogar coisa por aí não vai ajudar.","acordar":"Ninguém aqui precisa ser acordado. Muito menos por mim."}}}
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','adventures','ilha-camaleao','adventure.json')
os.makedirs(os.path.dirname(out),exist_ok=True)
json.dump(def_,open(out,'w'),ensure_ascii=False,indent=1)
print(len(L),len(I),len(R))
