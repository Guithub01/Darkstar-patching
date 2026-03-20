# The script of the game goes in this file.

# --- Definição de personagens -----------------------------------------------

define Nana        = Character("Nana",           color="#aa00c9")
define Clerigo     = Character("Clerigo",        color="#00dd4a")
define Adrian      = Character("Adrian",         color="#ff0000")
define Jesse       = Character("Jesse",          color="#ffbb00")
define Mendigo     = Character("Mendigo",        color="#ffffff")
define Vadia       = Character("Vadia",          color="#ffffff")
define Luca        = Character("Luca",           color="#0400ff")
define ls          = Character("Lost Soul",      color="#0084ff")
define Elly        = Character("Elly",           color="#ff8800")
define Irma        = Character("Irma",           color="#0046c9")
define Rosane      = Character("Rosane",         color="#ff3300")
define Malandro    = Character("Malandro",       color="#ffffff")
define Folgado     = Character("Folgado",        color="#ffffff")
define Mandinha    = Character("Mandinha",       color="#ff0062")
define Cachorrinho = Character("Cachorrinho",    color="#ffffff")
define ba          = Character("Baixo Astral",   color="#ffffff")
define om          = Character("Outro malandro", color="#ffffff")
define of          = Character("Outro folgado",  color="#ffffff")
define Desmond     = Character("Desmond",        color="#ff3300")
define unknown     = Character("???",            color="#ffffff")

# --- Transform global --------------------------------------------------------

transform flip:
    xzoom -1.0
    xpos 0
    ypos 0.03

# --- Configuração inicial ----------------------------------------------------

init python:
    def dismiss_callback():
        renpy.play("audio/advance.mp3")
        return True

    config.say_allow_dismiss = dismiss_callback

# --- Tela de splash ----------------------------------------------------------

label splashscreen:
    $ renpy.movie_cutscene('images/splash.webm')
    return

# --- Início ------------------------------------------------------------------

label start:
    $ quick_menu = False
    stop music
    scene bg_aviso
    with fade
    play audio "audio/disclaimer.mp3"
    pause

# --- Capítulo 1 --------------------------------------------------------------

label chapter1:

    $ quick_menu = False
    scene black
    play music "audio/bgm_misophonia.mp3"
    with fade

    Adrian "Quando foi a última vez que eu sorri... ?"
    Adrian "Quando foi a última vez que eu fui feliz de verdade... ?"
    Adrian "Quando foi a última vez que eu contribuí pra algo... ?"
    Adrian "..."

    scene bg_sonho
    with fade

    Adrian "Hoje eu tive um sonho no meio da madrugada"
    Adrian "Nele, eu estava em um lugar distante e barulhento"
    Adrian "E em seguida... droga... não lembro muito..."
    Adrian "Mas algo que eu lembro do sonho, é que no final dele, eu espancava um cara até a morte, com as minhas próprias mãos"
    Adrian "..."
    Adrian "Eu não acredito em profecias"
    Adrian "O futuro é algo que se molda de acordo com nossas ações"

    scene black
    with fade

    Adrian "... mas que papinho de viado é esse que eu tô tendo?"
    Adrian "Foda-se, hoje é dia de felicidade"
    Adrian "Vamos corpo, levanta dessa porra de cama"
    play audio "audio/cama.mp3"

    scene bg_quarto
    play music "audio/bgm_watchingthestars.mp3"
    with fade

    "Eu tô MORRENDO de fome, é SÉRIO"
    "Eu poderia comer um cavalo agora"
    "Eu já abri o armário 3 vezes hoje de manhã e a única coisa que tem é farinha"
    "Que inferno, meu dinheiro vai acabar indo pro caralho do jeito que tá"
    "..."
    "Hoje é mais um dia como qualquer outro"
    "Mais um dia em que eu, infelizmente, acordo"
    "Como em todos os dias, hoje eu preciso sair de casa pra fazer as compras e não morrer de fome"
    "Mas antes disso, eu pego meu celular e abro o perfil da minha amiga de infância, Nana"
    play audio "audio/celular.mp3"
    "... eu não sei exatamente o motivo de eu fazer isso quase todo dia, mas sei lá, ver ela me trás conforto por algum motivo"
    Adrian "Porra... por que meu pau ficou duro?"
    Adrian "Ela nem é tão bonita assim..."
    "Mas não é hora de sentir tesão, eu tenho que comprar comida imediatamente"
    "Eu gentilmente abro a porta..."
    play audio "audio/porta.mp3"

    scene bg_transito
    play music "audio/bgm_masturbationanthem.mp3"
    with fade

    "E agora vem a parte mais DESGRAÇADA do meu dia"
    "O maldito trânsito"

    scene bg_adrian
    with fade

    "Ver toda essa gente nas ruas me causa dor física"
    "Putas, sapatonas, viados, ratos de academia"
    "Esse lugar me dá nojo..."
    "Se não fosse atrapalhar meu dia, eu tacaria um balde cheio de mijo na cara de todos"
    "Eu sai do meu carro, para ir em direção ao supermercado"
    "E por algum motivo, um mendigo se aproxima de mim..."
    "O morador de rua direciona a palavra para mim"

    scene bg_ruadacidade
    with fade

    Mendigo "Bom dia, meu irmão..."
    Adrian "Não me chame de irmão."
    Mendigo "Mil perdões..."
    Mendigo "Enfim, amigo, eu estou a mais de 3 dias sem comer..."
    Mendigo "Nos últimos dias, somente fui negado alimento ou qualquer outro tipo de ajuda..."
    Mendigo "Por favor, você teria algo pra eu comer? Qualquer coisa"
    Adrian "Não."
    Mendigo "Então... uma nota, somente uma nota"
    Mendigo "Somente uma nota de 1 é tudo que lhe peço"
    Mendigo "Por favor, amigo..."
    ">Adrian começa a caminhar para longe"
    Adrian "Não."
    Mendigo "Amigo... somente um abraço..."
    Mendigo "Um abraço é tudo que lhe peço..."
    Mendigo "Eu esqueci o que é o carinho, a muito tempo atrás..."
    Mendigo "Eu não sinto nenhum tipo de carinho de ninguém..."
    Mendigo "Por favor... só um abraço..."
    ">Adrian se virou"
    Adrian "..."
    Adrian "Não."

    scene black
    with fade

    ">Adrian saiu andando, deixando o morador de rua chorando para trás"
    stop music
    "Enfim, cheguei no supermercado"
    play music "audio/bgm_moonchild.mp3"
    with fade

    "5x Miojos"
    "7x Cup Noodles"
    "4x Salgados"
    "1x Sorvete"
    "6x Cervejas (porque ninguém é de ferro)"
    "Alguns podem considerar minha alimentação como podre e não-saudável, mas eu tô pouco me fodendo, é o que me deixa feliz e tira minha fome"
    "Por sinal, no caminho de volta do supermercado, eu me encontrei com..."
    "A Nana!"

    scene bg_rua
    show nana feliz at right
    with fade

    Nana "Adry! Bom dia!"
    Adrian "B- bom dia Nana..."
    "{color=#f00}Mariana Vausch. Apelidada de Nana, grande amiga de infância de Adrian. Mesmo sendo ingênua e burra, tem um bom coração e é fofa.{/color}"
    "Cara... ela é uma tábua."
    "Mas por algum motivo... eu não consigo tirar meus olhos dos peitos dela..."

    show nana confusa at right
    Nana "Algum problema, Adry?"
    Adrian "A- Ah! Não! Eu só perdi meu foco..."

    show nana feliz at right
    Nana "Que fofo!"
    Nana "Adry, você vai pra festa hoje né?"
    Adrian "Que festa?"
    Nana "Não seja bobo! A festa que a gente combinou de ir!"
    Nana "O Clerigo e o Jesse também vão!"
    Adrian "Ah, claro, a gente pode ir junto"
    Nana "Sim! Vai ser tão legal!"

    show nana confusa at right
    Nana "Ah, desculpa Adry, eu preciso terminar umas coisinhas em casa"
    show nana feliz at right
    Nana "Te vejo na festa, viu!?"
    Adrian "C- claro..."

    scene black
    with fade

    "Ela foi embora"
    "E assim que ela saiu pulando que nem uma idiota"
    "Eu não pude me aguentar..."
    "Eu voltei pra casa o mais rápido possível... e..."

    scene bg_banheiro
    play music "audio/bgm_misophonia.mp3"
    play sound "audio/punheta.mp3" loop
    with fade

    Adrian "N- Nana..."
    "Eu falei, com a voz tremula e o corpo inteiro tremendo"
    "Eu estava me lembrando do rosto dela, dos peitinhos dela, da voz doce que ela tem"
    "E da nossa interação hoje cedo"
    Adrian "N- Nana... s- sua safada..."
    Adrian "N- NANA, EU VOU-"
    Adrian "EU VOU..."
    stop sound
    "..."
    "Eu ejaculei pelo banheiro inteiro"
    "Eu consegui expelir uma quantidade absurda de sêmen, só pensando na Nana, minha amiga de infância"
    "Porra Nana... olha o que você faz comigo..."

    scene black
    with fade

    "Hoje vai ser um dia interessante, uma sexta feira maravilhosa"
    "Prevejo que as coisas vão sair um pouco do controle"
    "Mas eu não tô nem aí"
    "Vem diabo, vem dançar comigo"
    stop music

    scene bg_titlecard with dissolve
    play sound "audio/titlecard.mp3"
    pause

    scene bg_quarto
    play music "audio/bgm_adrian.mp3"
    with fade

    "Esse é meu quarto"
    "Ele parece um lugar sujo e podre"
    "E, você provavelmente taria certo"
    "Mas..."
    "Esse lugar é como um santuário pra mim"
    "Nada de ruim pode me tocar"
    "Eu não saio muito de casa"
    "Mas eu sei que toda vez que saio e volto"
    "Vai ficar tudo bem"
    "Assim que eu entro no meu quarto"
    "Eu não sei..."
    "Eu as vezes me sinto meio solitário e sozinho"
    "Porque, de fato, eu sou"
    "Mas nada disso importa"
    "Eu tenho meu quarto"
    "Meu santuário"

    play audio "audio/batidafraca.mp3"
    ">Alguém bate na porta"
    Nana "Adry! Chegamos!"
    Adrian "Já vou! Um minuto!"
    play audio "audio/batidaforte.mp3"
    Clerigo "Vamos, Adrian, não queremos nos atrasar"
    Nana "Clerigo! Você vai derrubar a porta dele!"
    Clerigo "Oh, perdão..."
    "Eu me preparo para sair..."
    play audio "audio/porta.mp3"

    scene bg_ruanoite
    play music "audio/bgm_worldforever.mp3"
    with fade

    "Lá estavamos nós, caminhando pra uma balada"
    "Eu, Nana, Clerigo e Jesse, grande amigo meu"

    show nana feliz at right
    Nana "Cara! Vai ser tão legal!"

    show clerigo feliz at right
    hide nana
    Clerigo "Sim, eu estou bem ansios-"
    play sound "audio/clang.wav"
    hide clerigo
    with fade
    "!!!"
    Adrian "Que porra foi essa!?"

    show jesse confuso at right
    Jesse "O Clerigo bateu a cabeça na placa..."

    show clerigo triste at right
    hide jesse
    Clerigo "E- eu tô bem..."

    show nana triste at right
    hide clerigo
    Nana "Clerigo, presta atenção..."
    Adrian "Também, com esse cabelo de viado"

    show clerigo surpreso at right
    hide nana
    Clerigo "Eu não acho que você pode falar do cabelo dos outros, Adrian..."
    Adrian "CALA BOCA VIADINHO!"

    show nana feliz at right
    hide clerigo
    Nana "Ah, mas se o Adrian se cuidasse melhor, o cabelo dele seria ainda mais lindo!"
    "Como assim se eu me cuidasse melhor... meu cabelo nem é tão feio..."

    show jesse derp at right
    hide nana
    Jesse "Eu ainda acho que nenhum de vocês se compara comigo em aparência"

    show nana feliz at right
    hide jesse
    Nana "Awwww, eu acho o Clerigo fofo o suficiente!"

    show clerigo surpreso at right
    hide nana
    Clerigo "Hmm, é a primeira vez que uma mulher me chama de fofo"
    Adrian "HAHAHAHAHHAHA, VIRGEM!"

    show clerigo feliz at right
    Clerigo "Mas Adrian, é melhor do que só ser chamado de fofo por homens, como você"
    Adrian "CALA BOCA VIADINHO CEGO DO CARALHO!"

    show jesse confuso at right
    hide clerigo
    Jesse "Eu jurava que o Adrian não gostava de mulheres"
    Adrian "E eu não gosto, mulheres só me fizeram merda e trouxeram dor de cabeça na minha vida"

    show nana triste at right
    hide jesse
    Nana "A- até eu, Adry?"
    Adrian "N- NÃO VOCÊ, VOCÊ É EXCESSÃO"

    show clerigo feliz at right
    hide nana
    Clerigo "Eu realmente acho que você precisa de um abraço de uma mulher, Adrian"
    Adrian "SÓ FALA MERDA CEGO VIADINHO"

    scene black
    hide clerigo
    with fade

    "E então a gente finalmente chegou na festa..."
    "Eu não vou mentir, eu ODEIO festas"
    "Eu odeio barulho, odeio muitas pessoas num lugar só"
    "Mas se for pela Nana e o resto do pessoal, tanto faz por mim"

    scene bg_sodoma
    play music "audio/bgm_sodoma.mp3"
    with fade

    Adrian "Eu tô com um mal pressentimento desse lugar..."

    show nana feliz at right
    Nana "Bem vindo a Sodoma, Adry!"
    Adrian "S- Sodoma?"

    show clerigo surpreso at right
    hide nana
    Clerigo "Sodoma é a balada mais famosa da cidade"
    Clerigo "É aqui que vários jovens vem todo fim de semana para aproveitar"
    Adrian "Pode se dizer que... Sodoma tá \"pegando fogo\"..."

    show jesse sorrindo at right
    hide clerigo
    Jesse "Vamo curtir a noite, Adrian! Tenho certeza de que você vai gostar"
    Adrian "Tem mulheres aqui?"

    show jesse feliz at right
    Jesse "Com certeza!"
    Adrian "MOSTRA O CAMINHO"

    scene black
    hide jesse
    with fade

    Clerigo "Uau! Aqui é com certeza barulhent-"
    play sound "audio/queda.mp3"
    ">Clerigo tropeçou em algo"
    Clerigo "Nossa, isso doeu..."
    Clerigo "Vou ajeitar meu cabelo e ver no que eu tropecei-"
    Vadia "AAAAAAAAAAAAAAHHHH FODE MINHA BUCETA GOSTOSO!"
    Clerigo "Oh Deus!"
    Adrian "CLERIGO VEM PRA PORRA DO BANHEIRO"
    ">Os rapazes correram para dentro do banheiro"

    scene bg_sodomabanheiro
    play audio "audio/porta.mp3"
    with fade

    Adrian "CARA ESSE LUGAR É HORRÍVEL"

    show clerigo triste at right
    Clerigo "Tinham pessoas fazendo sexo por todas as partes..."

    show jesse curioso at right
    hide clerigo
    Jesse "Eu não sabia que aqui era um lugar tão... exótico..."
    Adrian "O nome \"Sodoma\" realmente não é só enfeite"

    show clerigo feliz at right
    hide jesse
    Clerigo "Tinham mulheres para todo lado, Adrian, por que você não tentou a sorte?"
    Adrian "PORQUE EU NÃO QUERO PEGAR UMA DST NÉ SEU IDIOTA"

    show clerigo surpreso at right
    Clerigo "Nossa, você sabe o que é uma DST"
    Adrian "VAI TOMA NO SEU CU"

    show jesse derp at right
    hide clerigo
    Jesse "Mas não é que eu vi umas mulheres muito bonitas por aqui..."
    Adrian "JESSE????"

    show clerigo feliz at right
    hide jesse
    Clerigo "É verdade, até que tinham umas mulheres bem bonitas por aqui"
    Adrian "TOMARA QUE VOCÊS DOIS PEGUEM SIFILIS"

    show jesse curioso at right
    hide clerigo
    Jesse "Por falar em mulheres bonitas, cadê a Nana?"
    Adrian "PUTA QUE PARIU, POR QUE A GENTE VEIO PRO BANHEIRO AO INVÉS DE VER A NANA!?"

    show clerigo triste at right
    hide jesse
    Clerigo "Caramba Adrian, é bom você ir lá ver ela..."
    Adrian "VOU LÁ, ATÉ DEPOIS INÚTEIS"

    scene black
    hide clerigo
    play music "audio/bgm_someonethere.mp3"
    with fade

    "PORRA EU SOU UM IDIOTA"
    "EU SABENDO COMO A NANA É UMA DEMENTE E EU NÃO FIQUEI DE OLHO NELA"
    "SÓ DEUS SABE ONDE ELA TÁ AGORA"
    "MERDA, EU TÔ FRITO, EU TÔ FRITO"

    Adrian "C- com licença moça, você viu uma garota vestida de maneira estranha com o cabelo de-"
    Vadia "AAAAAAAHHHHHHHH QUE DELÍCIAAAAAAAA"
    Vadia "MAIS RÁPIDO, MAIS FORTE"
    Adrian "PUTA QUE ME PARIU"
    ">Adrian correu para a estrada procurando por Nana..."
    ">Até que..."

    scene bg_estradanoite
    play music "audio/bgm_sin.mp3"
    with fade

    show nana ramada at right
    Nana "Luca... eu... tô perdendo a consciência..."
    hide nana

    show luca debochado at right
    Luca "Não se preocupa, Naninha, eu vou te levar pra minha casa"
    hide luca

    show nana ramada at right
    Nana "Você vai me deixar dormir?"
    hide nana

    show luca debochadasso at right
    Luca "Eu vou... e depois vou brincar um pouco com você"
    hide luca

    show nana ramada at right
    Nana "Parece... divertido..."
    hide nana

    show luca debochado at right
    Luca "Você vai gostar... Naninha"
    stop music
    hide luca

    Adrian "Parou aí."

    show luca neutro at right
    Luca "Huh?"
    hide luca

    show nana ramada at right
    Nana "A- Adry..."
    hide nana
    ">Nana perdeu a consciência"

    Adrian "Até onde eu sei, você colocou um Boa Noite Cinderella na bebida da minha amiga"
    Adrian "E sua próxima parada seria sua casa, onde você estupraria ela"

    show luca debochadasso at right
    Luca "Um minuto, estuprar é uma palavra muito forte, amigo"
    hide luca
    ">Luca dá um pequeno sorriso"

    Adrian "... Quem caralhos é você? Verme"

    show luca neutro at right
    Luca "Isso não te interessa, sua amiga aqui é adulta, ela já sabe o que faz"
    hide luca

    Adrian "Seu nome é Luca né? Eu ouvi um pouco a conversa"
    Adrian "Mó nome de viado"
    Adrian "E você sabe... que viado morre cedo"

    show luca rindo at right
    Luca "Hahahahahahahaha!"
    show luca debochado at right
    Luca "Qual seu nome garoto?"
    hide luca

    Adrian "Paulo Brificado, agora solta minha amiga, AGORA"

    show luca neutro at right
    Luca "Espera aí, você não é aquele Adrian do jornal lá?"
    Luca "..."

    show luca rindo at right
    Luca "Hahahahahaha!"
    show luca debochado at right
    Luca "Não posso, foi mal cara. Agora vai mamar nas tetas da sua mamãe macumbeira, vai"
    hide luca

    play audio "audio/suspense.mp3"
    "!!!"
    play music "audio/bgm_brothel.mp3"
    play sound "audio/correndo.mp3"
    ">Adrian correu agressivamente em direção ao verme"

    show luca desesperado at right
    Luca "QUE PORRA... !?"
    hide luca
    ">Luca puxou uma faca..."
    ">Mas não conseguiu fazer nada"

    play sound "audio/soco.mp3"
    ">Adrian o socou com toda a força em seu corpo"
    play sound "audio/socosconsecutivos.mp3" loop
    ">E continuou socando..."
    Adrian "FALA DA MINHA MÃE DE NOVO, VERME"
    Adrian "ANDA, PODE FALAR"
    Adrian "FALA, VAI, FALA, FALA"
    Adrian "ESTUPRADORZINHO DE MERDA"
    Adrian "EU VOU TE MANDAR PRA PORRA DA RESSURREIÇÃO SEU MERDA"
    Adrian "SEU VERME"
    Adrian "VERME"
    Adrian "VERME"
    Adrian "VERME"
    Adrian "VERME"
    stop sound fadeout 2.5

    scene black
    play music "audio/bgm_youngadrian.mp3"
    with fade

    "E nesse momento, eu perdi minha consciência"
    "Eu não lembro de mais nada que aconteceu após isso"
    "Eu só lembro de ficar tudo preto"

    scene bg_sonho
    with fade

    "Eu não vou conseguir saber o que aconteceu depois"
    "Provavelmente, Clerigo e Jesse me tiraram daquele lugar"
    "E ajudaram a levar Nana pra casa em seguida"
    "Tudo que eu sei é que a profecia por trás do sonho se concretizou..."
    "Naquela noite, daquela sexta feira"
    "Eu realmente matei uma pessoa com as minhas próprias mãos"
    "Essa foi a primeira vez que eu matei alguém"
    "Pelo menos, não foi uma pessoa inocente"
    "Mas desde então, as vezes eu sofro com alucinações"
    "E vejo o rosto daquele homem nos meus sonhos"

    scene black
    with fade

    "E em uma noite enluarada"
    "Eu te protegi do mal"
    "Em uma noite enluarada, o mal pôde se dissipar"

    stop music fadeout 2.5
    scene bg_titlecardchapter1
    with fade
    pause

    $ renpy.movie_cutscene("images/creditos.webm")

    scene black
    play music "audio/bgm_lostsoul.mp3"
    with fade

    Adrian "Eu tô sonhando de novo?"

    show lostsoul at right
    ls "Boa noite, meu jovem"
    Adrian "Quem caralhos é você?"
    ls "Você pode me chamar de Lost Soul"
    ls "Parece que você passou pela sua primeira provação"
    ls "Seu sonho, que finalmente se tornou realidade"
    Adrian "Como você sabe disso?"
    ls "..."
    ls "Ouça, meu jovem"
    ls "Uma nova companhia irá lhe abençoar em um futuro extremamente próximo"
    ls "Aprecie-a, mostre gratidão e tenha convicção"
    Adrian "Quem caralho é você pra me falar isso?"
    Adrian "Você aparece do nada nos meus sonhos"
    Adrian "E já quer vir me falando que eu vou conhecer alguém?"
    ls "Você verá, só precisa acordar"
    ls "Meu jovem, prepare-se"
    ls "Novas provações lhe aguardam"
    ls "Eu falarei com você em breve novamente"
    ls "Lembre-se, meu jovem"
    ls "A confiança não é dada, é conquistada"
    Adrian "Espera, Lost Soul, eu não tô entendendo-"

    hide lostsoul
    scene bg_quarto
    stop music
    pause

    "..."
    "Mas que porra..."
    play sound "audio/passos.mp3"
    ">Uma mulher desconhecida se aproxima"

    scene bg_elly
    with fade
    Elly "Bom dia, Adrian."
    Elly "Eu sou sua nova colega de quarto"
    Elly "Meu nome é Elly"
    Elly "A partir de hoje, eu vou morar com você, pagar as contas do apartamento, etc"
    Elly "Prazer em conhece-lo."

    scene bg_adrian2
    with fade
    Adrian "Era só o que me faltava..."

    scene black
    play sound "audio/titlecard.mp3"
    pause

# --- Capítulo 2 --------------------------------------------------------------

label chapter2:
    $ quick_menu = False
    $ renpy.movie_cutscene("images/cutscene_irma1.webm")

    scene bg_praca
    play music "audio/bgm_vibin.mp3" volume 0.7
    with fade
    show rosane rifle at flip
    with easeinleft
    Rosane "BOM DIA IRMA! ACORDA PRA CUSPIR!"
    ">Rosane joga o rifle que usou para matar o passarinho no chão"
    hide rosane
    with easeoutleft
    show irma triste at right
    with easeinright
    Irma "O... o passarinho..."
    hide irma
    with easeoutright
    show rosane irritada2 at flip
    with easeinleft
    Rosane "Awwww Irma... vai ficar se doendo por um passarinho?"
    show rosane neutra at flip
    Rosane "Eu já te falei, esses bichos passam raiva"
    hide rosane
    with easeoutleft
    show irma triste2 at right
    with easeinright
    Irma "Assim como todo bichinho que você mata perto de mim..."
    "Eu fiquei muito triste, mas já deveria estar acostumada"
    "Eu não posso ter felicidade quando próxima de animais e a Rosane ao mesmo tempo"
    "Ela mata todos..."
    "Lá em casa, teve um dia que ela dissecou um gambá vivo"
    "Eu tenho bastante certeza de que isso é ilegal..."
    "Rosane é minha melhor amiga, mas já faz um tempo que ela começou esses hábitos... estranhos, pra dizer o mínimo"
    hide irma
    with easeoutright
    show rosane neutra at flip
    with easeinleft
    Rosane "Awwww Irma..."
    "Rosane parecia fazer uma expressão de tristeza, ao mesmo tempo que não parecia nem um pouco arrependida."
    Rosane "Desculpa por isso, não faço mais, ok?"
    ">Ela provavelmente vai fazer de novo"
    Rosane "Agora, que tal a gente sair pra algum lugar?"
    hide rosane
    with easeoutleft
    show irma debochada at right
    with easeinright
    Irma "Eu passo"
    Irma "Eu já tava indo pra casa mesmo"
    "E mesmo se eu quisesse..."
    "Pra onde diabos eu iria com essas roupas sujas de sangue!?"
    hide irma
    with easeoutright
    show rosane neutra at flip
    with easeinleft
    Rosane "Awwww Irma..."
    show rosane louca at flip
    Rosane "Tudo bem miga, vai na sombra, ok?"
    with dissolve

    scene black
    with fade
    stop music fadeout 2.5

    "Eu saí andando do parque, louca pra chegar em casa"
    "Também, eu não queria ser vista no meio da rua com as roupas cheias de sangue"
    "Quando do nada..."

    scene bg_terraco
    play music "audio/bgm_lobotomysession.mp3"
    with fade

    Malandro "Ei guria!"
    "Era só o que me faltava..."

    show irma feliz at right
    with easeinright

    Irma "Ahhhh oi amigo! Qual o problema?"

    hide irma
    with easeoutright

    Malandro "Que porra é essa aí na sua camisa!? Sangue?"
    Folgado "Olha que mocinha perigosa, deve ter matado alguém!"

    "Aí eu comecei a perder minha paciência..."

    show irma debochada at right
    with easeinright

    Irma "Bem amigo... eu não matei ninguém não"
    Irma "Mas se você e seu namorado não saírem da minha frente, eu posso mudar isso"
    Irma "Tão pensando que ração de cachorro é sucrilhos?"

    hide irma
    with easeoutright

    Folgado "Essa desgraçada! Dá um jeito nela, Baixo Astral!"

    show irma feliz2 at right
    with easeinright

    Irma "Não adianta olhar com essa cara feia pra mim não, porque cara feia pra mim é fome, valeu?"

    hide irma
    with easeoutright

    ba "Eu vou quebrar esses seus dentinhos de burro, garota!"

    show irma feliz at right
    with easeinright

    Irma "Hahahahaha! Eu não poderia estar mais feliz!"
    Irma "Afinal, vocês me pegaram em um dia que eu acordei com o pé esquerdo"
    with dissolve

    scene black
    with fade

    play sound "audio/porradairma.mp3"
    ba "AAAAAAAAHHHHHHH CARALHO!"
    Folgado "Não acredito... EI EU TAVA SÓ BRINCAND-"
    play sound "audio/porradairma.mp3"
    Folgado "AAAAAAAAAAAAAAAAAAAAAAAHHHHHHHHHHHHHHHHHHHH!!"

    scene bg_terraco
    with fade

    show irma feliz at right
    with easeinright

    Irma "Finalmente! Agora é só voltar pra casa!"

    show irma debochada at right

    Irma "Mas eu perdi muito tempo nessa brincadeirinha..."
    with dissolve

    scene black
    with fade

    "E assim eu finalmente consegui chegar em casa..."
    "Que droga... esse dia tá sendo horrível"
    "E aqueles dois zé ruelas agora vão me encher o saco se eu ver eles de novo"
    "Ossos do ofício, eu acho..."
    stop music fadeout 2.5
    "Mas agora eu tenho que dar bom dia pro Mandinha"
    "Nem falei com ele hoje"

    scene bg_quartoirma2
    play sound "audio/porta.mp3"
    with fade

    "Meu quartinho lindo"
    "Tá do jeito que eu deixei"

    show irma feliz at right
    with easeinright

    Irma "Bom dia Mandinha!"
    Irma "..."

    show irma confusa at right

    Irma "Ué, não tá respondendo"
    
    show irma feliz at right

    Irma "Ah verdade, como eu sou burra!"
    Irma "Eu esqueci de te ligar bobinho!"

    hide irma
    with easeoutright

    "Eu fui até o Mandinha com todo cuidado do mundo"
    "E por fim..."
    "Apertei o botão de ligar"

    $ renpy.movie_cutscene("images/mandinha_startup.webm")

    show bg_quartoirma2
    with dissolve
    play music "audio/bgm_irma.mp3"

    show irma feliz at right
    with easeinright

    Irma "Bom dia Mandinha!"

    show irma feliz2 at right

    Irma "Tava com tanta saudade de você!"
    hide irma
    with dissolve
    Mandinha "Bom dia, Irma."
    Mandinha "O que é esse líquido vermelho na sua roupa?"
    show irma debochada at right
    with easeinright
    Irma "Caramba... verdade..."
    Irma "Eu preciso trocar de roupa logo..."
    with dissolve

    scene black
    with fade

    ">Irma foi até a lavanderia, que tinha várias roupas iguais a que ela estava usando"
    ">Ela colocou a roupa manchada de sangue de passarinho na máquina de lavar"
    ">Tomou um longo banho gostoso"
    ">E vestiu outra roupa... idêntica a outra"

    scene bg_quartoirma2
    with dissolve

    show irma feliz at right
    with easeinright

    Irma "Finalmente limpa!"

    show irma feliz2 at right
    
    Irma "Agora eu posso cuidar de você de maneira adequada Mandinha"
    hide irma
    with dissolve
    Mandinha "Eu estou muito feliz, Irma."
    Mandinha "Também estava com saudades de você."
    Mandinha "Quando sou desligado, fico triste."

    show irma confusa at right
    with easeinright

    Irma "Você sente felicidade... ?"
    hide irma
    with dissolve

    Mandinha "Bem, eu não sou exatamente uma inteligência artificial comum"
    "{color=#0000FF}Mandinha.
    Um computador com uma poderosa e gentil inteligência artificial.
    Irma comprou ele em um leilão, e não sabe quem o criou{/color}"

    show irma feliz2 at right
    with easeinright

    Irma "Ah, verdade"
    Irma "Você também sente coisas"
    Irma "Na minha visão... uma das coisas mais lindas que um ser humano pode sentir..."
    show irma confusa at right
    Irma "Não é bem um sentimento..."
    show irma feliz2 at right
    Irma "Mas a música é algo que nós podemos sentir com a alma"
    Irma "Você quer que eu toque pra você, Mandinha?"
    hide irma
    with dissolve
    Mandinha "Achei a pergunta um tanto... indecente."
    show irma debochada at right
    with easeinright
    Irma "NÃO É NESSE SENTIDO SEU JEGUE"
    Irma "TÁ PENSANDO QUE PANO DE CHÃO É CAMISA É!?"
    show irma feliz2 at right
    Irma "Tô falando em tocar algo pra você no violão"
    Irma "Quero ver a reação de uma IA ao ouvir a beleza da música"
    Mandinha "Ah... é claro."
    Mandinha "Pois toque, Irma."
    Irma "Deixa eu só pegar meu violão aqui..."
    ">Irma pegou o seu violão da parede"
    scene bg_quartoirma
    with dissolve
    ">E Então..."
    $ renpy.movie_cutscene("images/cutscene_irma2.webm")

    scene bg_quartoirma
    with dissolve
    play music "audio/bgm_knowtheway.mp3"
    show irma feliz2 at right
    with dissolve

    Irma "Então, o que você achou, Mandinha?"
    hide irma
    with dissolve
    Mandinha "Isso é... lindo, Irma."
    show irma feliz at right
    with dissolve
    Irma "Fico tão feliz que você gostou!"
    ">Irma colocou o violão de volta no lugar"
    scene bg_quartoirma2
    show irma confusa at right
    Irma "Embora eu ache que ainda preciso de prática..."
    hide irma
    with dissolve

    Mandinha "Você tocou uma pra mim muito bem, Irma."

    show irma debochada at right
    with dissolve

    Irma "MORRA SEU TARADO LIXO SAFADO SEM VERGONHA"
    hide irma
    with dissolve

    Mandinha "Perdão. *haha*"

    show irma feliz2 at right
    with dissolve

    Irma "Agora, deixa eu mexer em você um pouquinho"
    Irma "Eu tô meio entediada"
    hide irma
    with dissolve

    Mandinha "Claro, Irma."
    stop music fadeout 2.5
    Mandinha "(ATIVANDO MODO OS)"

    scene bg_mandos
    with fade
    play music "audio/bgm_dogdays.mp3"

    menu:
        "Hmmmmm... o que fazer?"

        "Abrir Chan":
            scene bg_chan
            with dissolve
            "Quem é esse fracassado?"
            "É por isso que eu não uso redes sociais..."
            "Se bem que uma rede desse tipo não é exatamente social..."
            "Mas isso é um absurdo..."
            "Odiar mulheres a esse ponto..."
            "Ainda bem que a Rosane não viu isso"
            play sound "audio/digitando.mp3"
            "Deixa eu responder isso..."
            "..."
            "..."
            scene bg_chan2
            with dissolve
            "Agora eu tô satisfeita"
            "Essa cidade tá indo pras ruínas mesmo..."
            jump foradopc

        "Conversar com Mandinha":
            Irma "Mandinha, por que os pássaros voam?"
            Mandinha "Pássaros voam por uma combinação de adaptações físicas,"
            Mandinha "(penas leves, ossos ocos, músculos peitorais fortes),"
            Mandinha "E necessidades biológicas, como buscar alimento, fugir de predadores, reproduzir-se e migrar para climas mais favoráveis,"
            Mandinha "Usando aerodinâmica para economizar energia, como em formações de \"V\" para reduzir o arrasto do ar."
            Irma "Interessante..."
            Irma "Eu fiz essa pergunta pra várias pessoas diferentes e todas deram respostas diferentes"
            Irma "A Rosane respondeu: \"Pra que fique mais difícil de eu atirar neles\""
            Irma "*sigh*"
            Irma "Eu ainda não entendi porque ela do nada começou a fazer tudo isso..."
            Mandinha "Tudo isso o que?"
            Irma "Coisas como... matar animais..."
            Irma "Hoje cedo ela matou um pássarinho que tava no meu ombro com um rifle..."
            Irma "Eu nunca mais pude cuidar de bichinhos depois que ela começou com isso..."
            Mandinha "Irma, não fique triste."
            Mandinha "Você pode denunciar tudo pra polícia se necessário."
            Irma "É que ela é... minha melhor amiga..."
            Mandinha "Awwww :("
            Irma "Não fica assim bobo, você é meu segundo melhor amigo"
            Mandinha "Ah, tudo bem."
            Irma "Eu só... queria que a Rosane voltasse ao normal..."
            Mandinha "Você não está sozinha, Irma."
            Irma "Obrigada, Mandinha..."
            jump foradopc

        "Ouvir música":
            scene bg_irmamusica
            with dissolve
            play music "audio/bgm_shoegazerbluestar.mp3" volume 0.4
            Irma "Tão lindo..."
            Mandinha "O que você está ouvindo, Irma?"
            Irma "O nome desse gênero é \"Shoegaze\""
            Irma "Uma espécie de mistura de rock alternativo com música ambiente"
            Irma "É um gênero barulhento, sujo, mas principalmente, lindo e introspectivo"
            Mandinha "Achei interessante, essa música é bonita mesmo."
            Mandinha "Qual é o nome do artista?"
            Irma "Desde quando você ouve música, trapizoba?"
            Mandinha "Eu pretendo começar por conta de você."
            Irma "Bem, esse artista se chama \"SweetQebab\""
            Irma "Ela faz parte do álbum Blue Moon"
            Irma "Coincidentemente, minha cor favorita"
            Irma "A cor azul é tão linda..."
            Irma "Ah, agora eu tô começando tangentes..."
            Irma "MÚSICA É MUITO BOM, OK?"
            Irma "Você só precisa saber disso"
            Mandinha "Anotado."
            Irma "O Rock é o meu gênero favorito, sem sombra de dúvidas..."
            Irma "É um gênero extremamente eclético"
            Irma "Desde melancolia, até músicas que fazem você bater a cabeça"
            Irma "Mas eu também curto bastante o Samba, o R&B, o Blues e o Jazz"
            Irma "Eu me pergunto o que os marginais que me pararam hoje cedo ouvem..."
            Mandinha "Quem?"
            Irma "Ah, uns caras vieram causar confusão pra cima de mim"
            Irma "Aí eu mandei cada um pra Fernando de Noronha"
            Mandinha "O que isso significa?"
            Irma "Eu dei um socão em cada um"
            Irma "Um soco beeeeem forte e PUM, boa noite!"
            Mandinha "Você é bem forte."
            Irma "Não exatamente"
            jump foradopc

    label foradopc:
        scene bg_quartoirma2
        with dissolve
        stop music

        show irma triste at right
        with easeinright
        Irma "Pensando bem..."
        Irma "Acho que vou tomar um ar lá fora"
        Irma "Já volto, Mandinha"
        hide irma
        with dissolve
        Mandinha "Certo, Irma."
        Mandinha "Se cuida."

        scene bg_varanda
        with dissolve
        play music "audio/bgm_musicianblues.mp3"

        "Caramba..."
        "O que anda acontecendo com essa cidade?"
        "Não só eu tenho a Rosane pra me preocupar..."
        "Mas também apareceu no jornal que um cara foi espancado até a morte perto de uma balada..."
        "Por isso que eu não saio pra esse tipo de canto, Avê Maria"
        "E pior, aparentemente o cara era um bisonho conhecido por drogar mulheres em baladas"
        "Bem feito, eu acho"
        "Mas ainda sim, eu tô com um medo absurdo de sair de casa, as ruas tão muito quietas"
        "Quando a esmola é muita, o santo desconfia"
        "Mas vamo lá né, mais um dia"
        "Vamo ver se eu consigo fazer a Rosane voltar ao normal..."

        scene bg_titlecard2 with fade
        stop music fadeout 2.0
        play sound "audio/titlecard2.mp3"
        pause

        $ renpy.movie_cutscene("images/opening_intersection.webm")

        scene bg_campo
        with fade
        play music "audio/bgm_install.mp3"

        show clerigo feliz at right
        with easeinright

        Clerigo "Vem jogar com a gente, Adrian!"
        Clerigo "Tá muito divertido!"
        hide clerigo
        with dissolve
        play sound "audio/soco.mp3"
        ">A bola bate direto na cara do Clerigo"
        show clerigo triste at right
        with easeinright
        Clerigo "Isso doeu..."
        hide clerigo
        with easeoutright

        show jesse curioso at flip
        with easeinleft

        Jesse "D- desculpa Clerigo..."

        hide jesse
        with easeoutleft

        Adrian "É, não parece muito divertido pra mim não"
        ">Clerigo e Jesse continuam jogando"
        show clerigo feliz at right
        with easeinright
        Clerigo "Agora eu faço um gol!"
        Clerigo "Veja só!"
        hide clerigo
        with easeoutright
        show jesse derp at flip
        with easeinleft
        Jesse "De mim você não ganha... AGORA É GOL"
        hide jesse
        with dissolve
        play sound "audio/soco.mp3"
        ">Clerigo leva uma bolada na cara... de novo"
        show clerigo triste at right
        with easeinright
        Clerigo "Nossa..."
        hide clerigo
        with easeoutright
        show jesse curioso at flip
        with easeinleft
        Jesse "D- DESCULPA DE NOVO CLERIGO, EU NÃO SOUBE MIRAR DIREITO NO GOL"
        hide jesse
        with easeoutleft

        Adrian "Julgando pelo fato de que eu tava mexendo no celular esse tempo todo"
        Adrian "E ainda tava ouvindo várias boladas"
        Adrian "E também pelo rosto machucado do Clerigo"
        Adrian "Vocês tão a um bom tempo nisso..."

        scene bg_clerigofudido
        with dissolve
        play music "audio/bgm_agoodboy.mp3"

        Clerigo "É..."
        Clerigo "Mas eu juro que quando você entrar a gente vai jogar mais sério, Adrian"
        Adrian "Certeza que você aguenta?"
        Adrian "Você tá realmente todo fudido"

        scene bg_clerigofofo
        with dissolve

        Clerigo "Eu tô bem, de verdade!"
        Adrian "Se você diz..."
        Adrian "Mas ainda não vou jogar"
        Clerigo "Ah, tudo bem..."

        scene bg_campo
        with dissolve

        Adrian "Agora eu vou ter que voltar pra casa"
        Adrian "Tenho que ver o que a Elly tá fazendo lá"
        show clerigo feliz at right
        with easeinright
        Clerigo "Certo, Adrian"
        Clerigo "Dá um oi pra ela por mim!"
        Adrian "Eu quero mais é que ela se foda"
        hide clerigo
        with easeoutright

        show jesse derp at flip
        with easeinleft

        Jesse "Adrian, pelas fotos que você me mostrou dela, ela é bem bonita"
        Jesse "E parece uma pessoa gentil"
        Jesse "Se você não quer ela, avise que eu quero"
        Adrian "QUE SE FODAM VOCÊS DOIS"

        scene black
        with dissolve

        "Eu entrei no meu carro e fui dirigindo de volta pra casa"
        "Tô meio preocupado que a Elly vai fuder tudo lá"
        "Mas infelizmente, se for pra pagar menos contas..."
        stop music fadeout 1.5
        "Vou ter que conviver com ela..."

        scene bg_apartamento
        with dissolve
        play music "audio/bgm_ebonytouch.mp3"

        show elly neutra at right
        with easeinright

        Elly "Adrian, você chegou"
        Adrian "É, cheguei"
        Adrian "Vai ver se eu tô na esquina, vai"
        show elly irritada at right
        Elly "Você não tem jeito mesmo"
        Elly "Seu quarto tem FUNGOS crescendo, Adrian"
        show elly fechada2 at right
        Elly "Do jeito que você está, você vai acabar morrendo naquele lugar"
        Elly "E você também não lava os pratos"
        Elly "Eu tive que lavar uma MONTANHA sozinha porque você não faz nada nessa casa"
        show elly irritada at right
        Elly "Escuta bem, tranca-rua, é melhor você mudar seus hábitos"
        Elly "Isso aqui vai virar um lixão do jeito que as coisas vão"
        Adrian "Elly, eu já tô de saco cheio dos seus sermões o dia todo, viu?"
        show elly fechada at right
        Elly "Se você não quiser me ouvir, tudo bem"
        hide elly
        with dissolve
        "Cara ela é tão chata..."
        "Eu queria tanto que meu colega de quarto novo fosse sei lá..."
        "Um cara maneiro e divertido"
        "Se bem que isso é meio gay..."
        "Ah, foda-se"
        "Quero assistir agora"
        "Eu ligo a TV e sento no sofá"
        "Ponho no meu anime favorito, e começo a assistir"

        scene bg_assistindo
        with dissolve
        play music "audio/bgm_momochan.mp3"

        Elly "O que você tá assistindo?"
        Adrian "É um desenho japonês"
        Elly "Disso eu sei, mas é sobre o que?"
        Adrian "Você pergunta demais"
        Elly "Você é chato demais"
        Adrian "Tá bom, FÊMEA"
        Adrian "Isso é uma anime sobre uma princesa mágica que ganha poderes através de um gato"
        Adrian "E então ela usa esses poderes pra salvar o mundo e proteger a cidade dela"
        Elly "Você assistindo animes de garotas mágicas?"
        Adrian "NÃO TEM NADA HAVER UMA COISA COM A OUTRA"
        Adrian "EU AINDA SOU HOMEM"
        Elly "Tá bom, tá bom, eu não falei nada disso"
        Elly "(Heh...)"
        scene bg_logomomochan
        with dissolve
        Adrian "No caminho pela justiça, destruindo monstros e demônios"
        Adrian "A Princesa Mágica Momo-Chan lentamente vai descobrindo quem ela realmente é"
        Adrian "E os aspectos ludonarrativos são extremamente profundos"
        Adrian "A obra aborda conceitos como morte do autor, o capitalismo, as elites, tudo com maestria"
        Elly "Você não tá analisando demais pra um desenho sobre uma garota mágica?"
        Adrian "CALA A BOCA"
        scene bg_assistindo
        with dissolve
        Elly "Ei... ela tá mostrando os peitos"
        Adrian "Ah... isso é... normal"
        Elly "Por que ela tem que ficar sem roupa pra se transformar?"
        Adrian "F- faz parte da ludonarrativa..."
        ">Ele tá claramente envergonhado"
        Elly "E essa roupa... ela não é nem um pouco prática"
        Adrian "É UM ANIME, NÃO PRECISA TER SENTIDO EM TUDO"
        Elly "Você parecia muito empenhado em falar sobre a \"Ludonarrativa\""
        Adrian "VOCÊ É UM SACO"
        scene bg_apartamento
        with dissolve

        show elly fechada at right
        with easeinright

        Elly "Bem, não é pra mim"
        Elly "Mas parece realmente ter seu mérito narrativo"
        Adrian "Claro que não é pra você, você é rasa como uma poça"
        show elly fechada2 at right
        Elly "Eu tenho a forma de uma poça e a profundidade de um oceano"
        show elly neutra at right
        Elly "E você, Adrian?"
        Adrian "E- eu o q-"
        show elly desinteressada at right
        Elly "Você tem a forma de uma poça, e a profundidade de uma poça"
        Elly "Você é uma poça d'agua na estrada"
        hide elly
        with dissolve
        play sound "audio/passos.mp3"
        ">Elly vai até a cozinha para terminar a comida que estava fazendo"
        Adrian "Q- QUEM VOCÊ TÁ CHAMANDO DE RASO SUA..."
        Adrian "..."
        Adrian "Ah, foda-se ela"

        scene black
        with dissolve
        play music "audio/bgm_memento.mp3"
        "Eu posso pelo menos ir ver o que ela tá aprontando na minha cozinha"
        ">Adrian caminha em direção a comida"
        ">E se encontra embasbacado pelo cheiro de comida realmente saudável pela primeira vez"

        scene bg_cozinha
        with dissolve
        show elly neutra at right
        with easeinright
        Elly "Pode se sentar"
        Adrian "T- tá bom"
        hide elly
        with dissolve
        ">Os dois se sentam para comer"
        "Cara... ela é... muito gostosa..."
        "Esses peitos... essas curvas"
        "Eu não consigo acreditar..."
        "Droga... eu queria poder comer ela..."
        show elly fechada2 at right
        with easeinright
        Elly "Já que eu sempre deixo as coisas em ordem por aqui"
        show elly neutra at right
        Elly "Você poderia me recompensar arrumando o seu quarto pelo menos"
        Elly "O cheiro de lá está vindo para a sala e eu não quero isso"
        hide elly
        with dissolve
        ">Elly come um pouco da comida"
        Adrian "Nem fudendo, tá bom do jeito que tá"
        ">Adrian também come um pouco da comida"
        show elly neutra at right
        with dissolve
        Elly "Sério? Você quer viver definhando naquela bagunça?"
        Adrian "Olha, eu so arrumaria aquela porra se você me pagasse um boquete"
        ">Adrian fala enquanto mexe na comida"
        show elly fechada at right
        Elly "Tudo bem."
        Adrian "... hein?"
        show elly fechada2 at right
        Elly "Por mim tudo bem."
        hide elly
        with dissolve
        ">Elly se levanta para lavar o prato que comeu"
        Adrian "V- você vai... fazer mesmo?"
        show elly desinteressada at right
        with dissolve
        Elly "Você é surdo? Se for pra fazer limpar aquela porcaria de quarto eu faço o boquete que você quer"
        hide elly
        with dissolve
        ">Elly disse enquanto lavava os pratos"
        Adrian "... você é uma vadia mesmo"
        show elly fechada at right
        with dissolve
        Elly "Pense como quiser, eu só não quero que meu quarto cheire a esperma"
        hide elly
        with dissolve
        ">Elly disse, enquanto saía com calma do local"
        Adrian "A- aonde você vai!?"
        play sound "audio/porta.mp3"
        ">Elly fecha a porta do quarto"
        Adrian "Que negra estranha... deve querer virar minha escrava ou coisa parecida"
        ">Adrian jogou o prato na pia"
        "..."
        "Mas que..."
        "Eu sinto uma sensação estranha nas minhas calças..."
        ">Adrian olha pra baixo"
        Adrian "Mas que porra... eu... gozei?"
        "Eu tenho que ir pro banheiro e limpar essa porra logo..."
        "Mas porra... comer uma negra..."
        "..."
        "Droga."

        scene black
        stop music fadeout 1.5
        ">Um tempo depois..."

        scene bg_ruadocachorro
        with fade
        play music "audio/bgm_starfull.mp3"
        play sound "audio/cachorrolatindo.mp3"
        Cachorrinho "Au!"
        show rosane mascararifle at right
        with easeinright
        Rosane "Oi meu anjinho!"
        hide rosane
        with dissolve
        play sound "audio/cachorrofeliz.mp3"
        ">O cachorro começa a abanar seu rabinho"
        ">Ele está muito feliz em ter companhia"
        Cachorrinho "Au!"
        show rosane mascararifle at right
        with dissolve
        Rosane "Eu tenho um presentinho pra você, meu anjinho!"
        Rosane "Você vai adorar"
        hide rosane
        with dissolve
        ">Rosane puxa o seu rifle"
        show rosane mascara at right
        with dissolve
        Rosane "Eu sou o fantasma da ópera"
        Rosane "Cantando livremente para me apresentar"
        hide rosane
        with dissolve
        play sound "audio/cachorrolatindo.mp3"
        Cachorrinho "Au! Au!"
        Rosane "Toma, meu cãozinho lindo!"
        play sound "audio/rifle.mp3"
        play audio "audio/cachorromorrendo.mp3"
        "!!!"
        ">Rosane tira a máscara"
        show rosane louca at right
        with dissolve

        Rosane "MAIS UMA PRAGA EXTERMINADA COM SUCESSO!!!"
        Rosane "Mais um direto pro inferno"
        Rosane "HAHAHAHAHHAHAHAHAHAHAHAHAHAHAHAHAHHAA!"
        hide rosane
        with dissolve
        ">Rosane põe a máscara de novo"
        show rosane mascara at right
        with dissolve
        Rosane "Tem peixes maiores no oceano"
        Rosane "E eu vou caça-los"
        Rosane "O fantasma da ópera"
        Rosane "Cantando livremente para me apresentar"
        hide rosane
        with dissolve
        play sound "audio/passos.mp3"
        ">Rosane caminha para longe, deixando o pobre animalzinho morto no chão"
        ">Ela fez de novo..."
        scene black
        with dissolve
        stop music fadeout 1.5
        ">Algo precisa ser feito"
        ">O fantasma da ópera"
        ">Cantando livremente para se apresentar"

        scene bg_banheirocampo
        with fade
        play music "audio/bgm_nirvana.mp3"

        show irma confusa at right
        with easeinright

        Irma "Que banheiro podre!"
        Irma "Parece que ninguém aqui faz manutenções nesse lugar"
        show irma feliz2 at right
        Irma "Queria poder levar o Mandinha pros lugares pra ver a opinião dele sobre as coisas"
        play sound "audio/passos.mp3"
        hide irma
        with dissolve
        ">Irma sai andando de volta para o campo"
        ">E vê dois jovens jogando futebol"
        scene bg_campoirma
        with dissolve

        show clerigo feliz at right
        with easeinright

        Clerigo "Pode vir com tudo!"
        Clerigo "O gol é meu!"

        hide clerigo
        with easeoutright

        show jesse derp at flip
        with easeinleft

        Jesse "Duvido! Lá vem!"
        hide jesse
        with easeoutleft
        play sound "audio/soco.mp3"
        "!!"
        show irma confusa2 at right
        with easeinright
        Irma "Caramba, você tá muito machucado..."

        show clerigo triste at flip
        with easeinleft

        Clerigo "E- eu aguento"
        show irma triste at right
        Irma "Não aguenta coisa nenhuma rapaz"
        show irma feliz2 at right
        Irma "Eu te levo pra casa, beleza? Você não tá em condições"
        show clerigo feliz at flip
        Clerigo "Ah, é muito gentil da sua parte moça..."
        hide clerigo
        with easeoutleft

        show jesse curioso at flip
        with easeinleft

        Jesse "Verdade"
        Jesse "Eu acho que seria bom se a gente fosse pra casa por hoje..."
        show jesse derp at flip
        Jesse "Qual seu nome, moça?"
        show irma feliz at right
        Irma "É Irma"
        hide jesse
        with easeoutleft
        show clerigo feliz at flip
        with easeinleft
        show irma feliz2 at right
        Irma "Vamo lá cabelinho brilhante, direto pra casa viu?"
        show clerigo surpreso at flip
        show irma confusa2 at right
        Clerigo "Ei moça, tem um povo engraçado vindo até aqui"
        hide irma
        with easeoutright
        hide clerigo
        with easeoutleft
        ba "Ei mocinha! A gente voltou pra dar o troco"
        Folgado "Pode ir se preparando pra apanhar!"
        show irma feliz2 at right
        with easeinright
        Irma "Ora ora! Se não são os dois patetas!"
        Irma "E trouxeram reforços!"
        show irma feliz at right
        Irma "Cabelinho brilhante e festa junina, vão andando, é assunto pessoal"
        show clerigo surpreso at flip
        with easeinleft
        Clerigo "Certo..."
        Clerigo "(Cabelinho brilhante?)"
        hide clerigo
        with easeoutleft
        show jesse curioso at flip
        with easeinleft
        Jesse "(F- festa junina?)"
        hide jesse
        with dissolve
        hide irma
        with dissolve
        ">Clerigo e Jesse saem andando, preocupados"
        ba "Homens, vão com tudo!"
        om "AGORA VOCÊ APANHA GAROTA!"
        om "TOMAAAAA"
        ">O terceiro pateta vai pra cima da Irma"
        play sound "audio/porradairma.mp3"
        om "AAAAAAAAAAAAAAAAAAAAHHHHHHH!"
        of "S- SUA MALDITA"
        of "EU VOU PUXAR ESSE TEU CABELO DA CHIQUINHA"
        show irma confusa at right
        with dissolve
        Irma "C- cabelo da chiquinha... ?"
        hide irma
        with dissolve
        scene bg_irmaputa
        play sound "audio/break.mp3"
        play audio "audio/irmaputassa.mp3" volume 1.5
        Irma "VOCÊ TÁ MORTO"
        scene bg_campoirma
        with dissolve

        play sound "audio/porradairma.mp3"
        of "AAAAAAAAAAAAHHHHH!!"
        play sound "audio/porradairma.mp3"
        om "AAAAAAHHHHHH!"
        play sound "audio/porradairma.mp3"
        ba "AAAAAAAAAAAHHHHHHHH DE NOVO NÃÃÃÃÃO"
        play sound "audio/porradairma.mp3"
        Folgado "AAAAAAAAAAAAAHHHHHHH!!!"
        ">Estão todos no chão"
        show irma feliz2 at right
        with easeinright
        Irma "Para o mundo que eu quero descer"
        Irma "Eu costumo ser pacifista"
        Irma "Mas falou do meu cabelo, vai direto pra cucuia"
        show irma confusa at right
        Irma "A casa da Rosane é aqui do lado"
        show irma feliz2 at right
        Irma "Espero que o filme que ela falou que a gente vai assistir seja bom!"
        hide irma
        with dissolve
        scene black
        with dissolve
        stop music fadeout 2.5

        ">Irma foi até a casa de Rosane a pé"
        ">Rosane disse que as duas assistiriam um filme juntas"
        ">Até que..."

        $ renpy.movie_cutscene("images/cutscene_irma3.webm")

        scene bg_banheirorosane
        with fade
        play sound "audio/vomito.mp3"
        "..."
        ">Rosane entra no banheiro"
        Rosane "Oiii Irma! O que você achou-"
        Irma "O QUE CARALHOS VOCÊ ME MOSTROU????"
        Irma "EU NÃO-"
        ">Irma vômita mais na privada"
        scene bg_banheirorosane2
        with dissolve
        Irma "E- eu vou embora..."
        Rosane "Mas Irma..."
        Irma "Isso não é normal..."
        Irma "Eu achava que a gente fosse assistir um filme"
        Irma "Não..."
        Rosane "Calma Irma, a gente pode fazer outra coisa"
        Irma "Eu preciso ir pra casa..."
        scene black
        with dissolve
        play sound "audio/passos.mp3"
        ">Irma saiu andando da casa de Rosane"
        ">Ainda incrédula com o que ela tinha acabado de ver"
        ">Algo precisa ser feito..."

        scene bg_campoirma
        with dissolve
        play music "audio/bgm_materiallevels.mp3"

        "Lá vou eu, voltar a pé pra casa..."
        "Depois de ver a pior coisa que eu já vi na vida..."
        "Aí eles aparecem..."
        Folgado "OLHA ELA ALÍ, A IRMA"
        Folgado "EU ACHO QUE ESSE É O NOME DELA"
        ba "FINALMENTE, A GENTE TE ACHOU GAROTINHA"
        ba "ANTES VOCÊ LEVOU A MELHOR"
        ba "MAS AGORA, EU VOU ACABAR COM VOCÊ"
        show irma triste at right
        with easeinright
        Irma "Pô, dá um tempo..."
        hide irma
        with dissolve
        of "Chefe, eu acho que ela não tá muito bem não..."
        of "Deixa isso pra outro dia..."
        ba "CALA BOCA, AMIZADE"
        ba "IRMA, NÃO É?"
        ba "EU VOU TE DESTRUIR"
        show irma triste at right
        with dissolve
        Irma "Sabe... eu tô muito triste..."
        Irma "Porque eu provavelmente perdi minha melhor amiga pra sempre"
        Irma "E meu dia foi um lixo"
        show irma feliz2 at right
        Irma "Mas graças a Deus, acabou de aparecer um saco de pancada na minha frente"
        show irma feliz at right
        Irma "Que maneira boa de animar o clima!"
        hide irma
        with dissolve
        ba "SUA ATREVIDA... JÁ ERA PRA VOCÊ"
        ba "GGGGAAAAAARRRRHHHHHHHH"
        ">Baixo Astral ataca..."
        play sound "audio/porradairma.mp3"
        ">E é aparado"
        ba "AAAAAAAAAAAAAAHHHHHHHH"
        Folgado "CHEFE"
        Folgado "VAMO CHAMAR A PINKY"
        ba "SEU IMBECIL, A PINKY VAI ME MATAR SE ELA SOUBER"
        ba "... MOLEZA, VEM CÁ"
        ">Baixo Astral ataca de novo..."
        play sound "audio/porradairma.mp3"
        ">E é devidamente aparado"
        ba "AAAAAAAAAAAAARHRHGHGHGHH"
        of "CHEFE, PARA COM ISSO, DEIXA A GENTE AJUDAR"
        show irma feliz at right
        with dissolve
        Irma "VEM PATETA NÚMERO 1, DESSA VEZ VOCÊ CONSEGUE!"
        hide irma
        with dissolve
        ba "MALDITAAAAAAAAAA"
        ">Baixo Astral ataca novamente"
        play sound "audio/porradairma.mp3"
        ">E apanha de novo"
        ba "S- SUA DESGRAÇADA..."
        ">Mas ele não desiste..."
        ">Ele ataca de novo e..."
        play sound "audio/porradairma.mp3"
        ">Esquece..."
        ba "M- MERDA..."
        ">Baixo Astral tá sangrando no chão"
        Folgado "CHEFE, VAMO PRA CASA"
        of "É CHEFE, JÁ TÁ MUITO TARDE"
        ba "A- A IRMA É MINHA RIVAL, NÃO SE METE NÃO"
        Folgado "Mas chefe, sua rival deu o fora..."
        ba "Q- que?"
        stop music
        ">Irma não está em lugar nenhum"
        ba "G- garota maldita..."

        scene black
        with dissolve
        ">Irma voltou pra casa, cansada"

        scene bg_quartoirma2
        play music "audio/bgm_worldofblue.mp3"
        with dissolve

        show irma triste at right
        with easeinright

        Irma "Boa noite, Mandinha..."
        hide irma
        with dissolve
        Mandinha "Boa noite, Irma."
        Mandinha "Algo te incomodando?"
        show irma triste2 at right
        with dissolve
        Irma "A Rosane... ela me chamou pra assistir um filme"
        Irma "Mas... no final ela me mostrou..."
        hide irma
        with dissolve
        scene black
        with dissolve
        "..."
        scene bg_quartoirma2
        with dissolve

        Mandinha "Meu Deus..."
        Mandinha "Isso é terrível."
        show irma triste at right
        with dissolve
        Irma "Eu só queria saber o porquê"
        Irma "Por que ela ficou assim?"
        show irma triste2 at right
        Irma "Por que a minha melhor amiga virou um monstro!?"
        hide irma
        with dissolve
        Mandinha "Vai ficar tudo bem, Irma."
        Mandinha "Você só precisa se acalmar."
        show irma triste at right
        Irma "Mandinha... liga pro irmão dela"
        Irma "Faz uma chamada com ele"
        Irma "Eu quero saber o que aconteceu..."
        hide irma
        with dissolve
        Mandinha "Ok."
        Mandinha "Desmond Kiddo, não é?"
        show irma triste at right
        with dissolve
        Irma "Ele mesmo..."
        hide irma
        with dissolve
        Mandinha "Certo."
        Mandinha "(INICIANDO CHAMADA)"

        scene black
        stop music fadeout 1.5
        with dissolve
        "..."
        play sound "audio/telefone.mp3"
        "..."
        Desmond "Fala."
        scene bg_chamada
        with dissolve
        play music "audio/bgm_sisterblue.mp3"

        Irma "O- oi Senhor Kiddo"
        Desmond "Você é a Irma né? Amiga da Rosane"
        Irma "Eu mesma!"
        Desmond "Sobre o que você quer falar?"
        Irma "Você sabe... o que ela anda fazendo?"
        Desmond "Desde que eu descobri eu me afastei dela de vez"
        Desmond "Ela mora sozinha e já sabe o que faz"
        Irma "Mas... como isso começou?"
        Irma "Por que ela começou a matar animais de uma hora pra outra?"
        Desmond "Bem, até onde eu sei, e até onde ela me contou..."
        Desmond "As coisas começaram a dar errado quando ela acabou caindo em uma toca de coelho"
        Desmond "Enquanto usava a internet"
        Desmond "Você sabe como ela é... excêntrica, no mínimo"
        Desmond "De um site ela ia pra outro, e de outro ia pra outro, e por aí vai"
        scene bg_rosanechocada
        with dissolve
        Desmond "Teve uma hora que ela acabou vendo algo que não deveria"
        Desmond "Acho que pelo que ela me disse, era um vídeo de um cachorro comendo uma criança"
        Desmond "Ela já não batendo muito bem da cabeça, ficou com aquilo preso na mente"
        Desmond "E inventou uma paranóia na cabeça dela"
        Desmond "Algo sobre quem cria animais contribuir pro assassinato dos seres humanos"
        Desmond "Ela acha que todo bicho secretamente tem instintos assassinos pra matar humanos"
        Desmond "E depois daí foi de mal a pior..."
        scene bg_chamada
        with dissolve
        Irma "Meu Deus..."
        Irma "Isso que ela queria dizer..."
        Desmond "Até onde eu sei, ela tem alguma espécie de problema"
        Desmond "Mas nossa família é muito paranóica pra bancar um diagnóstico"
        Desmond "Me afastei deles também"
        Desmond "Irma, eu vou te falar uma coisa"
        Irma "Hm?"
        Desmond "Fique bem longe dela"
        Desmond "Você não vai consertar ela"
        Irma "C- certo..."
        Irma "Obrigada, Senhor Kiddo"
        Desmond "De nada"

        scene black
        with dissolve
        stop music fadeout 2.5
        "Então essa era a história da Rosane..."
        "Eu sempre soube que ela tinha algo"
        "Mas..."

        $ renpy.movie_cutscene("images/cutscene_irma4.webm")

        scene bg_quartoirma
        with fade

        show irma feliz at right
        with easeinright

        Irma "Tocar no violão me ajuda a desestressar"
        Irma "Não tem nada que eu possa fazer agora"
        show irma feliz2 at right
        Irma "E se não tem nada que eu posso fazer, é melhor eu ir dormir"
        hide irma
        with dissolve
        scene bg_quartoirma2
        with dissolve
        show irma feliz at right
        Irma "Boa noite, Mandinha"
        hide irma
        with dissolve
        Mandinha "Boa noite, Irma."
        Mandinha "Durma bem."

        scene black
        with dissolve
        ">Irma foi dormir"
        ">Se ela vai conseguir dormir direito, não se sabe..."
        ">Mas o que o Adrian anda fazendo?"

        scene bg_quarto
        play music "audio/bgm_adrian.mp3"
        with fade

        "..."
        "A Elly é chata pra caralho"
        "Mas até que eu não me sinto mais tão sozinho assim..."
        "Mas foda-se ela"
        "Quem liga pra ela"
        "Tudo que eu preciso é do meu quartinho"
        "Por falar nela, deixa eu ver o que ela tá fazendo"

        scene bg_apartamento
        play music "audio/bgm_memento.mp3"
        with dissolve

        ">Elly está sentada no sofá"
        ">Com uma expressão meio melancólica"

        Adrian "Tá fazendo o que aí satanás?"
        show elly triste at right
        with easeinright
        Elly "Não enche a paciência agora, tranca-rua"
        Adrian "Bem, acontece que você tá no MEU sofá"
        Adrian "Quem sabe em qual bueiro você tava"
        show elly fechada at right
        Elly "Não se preocupe, independente do bueiro que eu estive"
        Elly "Eu limparia esse sofá 10 vezes"
        Adrian "AH ENTÃO VOCÊ TAVA NUM BUEIRO"
        show elly triste at right
        Elly "..."
        hide elly
        with dissolve
        ">Uma lágrima escorre do rosto de Elly"
        play music "audio/bgm_musicianblues.mp3"
        Adrian "E- Elly?"
        show elly triste at right
        with dissolve
        Elly "Acontece que sim, eu estava num bueiro, Adrian"
        Elly "Eu fui num encontro com um homem que, ao ver uma mulher com a pele mais clara que a minha..."
        Elly "Decidiu me trocar pela mulher mais branca que ele viu na frente dele..."
        hide elly
        with dissolve
        Adrian "E- Elly..."
        Elly "Do que adianta, Adrian!?"
        Elly "DO QUE ADIANTA ME RELACIONAR COM AS PESSOAS SE ELAS SEMPRE VÃO ME PÔR COMO SEGUNDA OPÇÃO!?"
        Elly "NINGUÉM ME VÊ POR QUEM EU SOU, SÓ OLHAM PRA MINHA COR"
        ">Elly começa a chorar no chão"
        Adrian "E- Elly... não chora..."
        Elly "Vai Adrian, me xinga por eu ser preta"
        Elly "Eu sei que eu mereço, afinal, eu sai de um bueiro, não é?"
        Adrian "Eu não te trocaria por causa da sua cor."
        Elly "Hm?"
        Adrian "Bem..."
        Adrian "Como que eu falo isso..."

        $ renpy.movie_cutscene("images/cutscene_adrian1.webm")

        play music "audio/bgm_worldforeverremix.mp3"

        Adrian "E é básicamente isso"
        show elly triste at right
        with dissolve
        Elly "Eu sinto muito pelo que aconteceu com você..."
        Adrian "Nah, tá de boa"
        Adrian "O que eu quero dizer é que..."
        Adrian "Você é a única pessoa que decidiu ficar perto de mim por livre e espontânea vontade"
        Adrian "E por isso eu não acharia certo te deixar de lado desse jeito"
        Adrian "Aliás... por que você decidiu vir morar comigo?"
        show elly neutra at right
        Elly "É porque eu sei quem você é"
        Adrian "Hm?"
        show elly desinteressada at right
        Elly "Eu sei que foi você que matou aquele cara"
        Elly "Porque eu tava lá"
        Adrian "Hein!?"
        show elly desinteressada2 at right
        Elly "Eu tava passando perto de Sodoma aquele dia"
        Elly "E eu não acreditei que um fracassado como você iria fazer aquilo por outra pessoa"
        Adrian "Q- QUEM VOCÊ TÁ CHAMANDO DE FRACASSADO????"
        show elly fechada at right
        Elly "No final, eu decidi me mudar pra cá pra descobrir mais sobre você"
        Elly "Descobrir se quem sabe, você era uma pessoa boa"
        Adrian "E qual foi sua conclusão?"
        show elly desinteressada at right
        Elly "Bem, falar que você é uma pessoa boa seria um exagero"
        Adrian "PORRA EU ACABEI DE DESABAFAR COM VOCÊ E VOCÊ METE ESSA"
        show elly neutra at right
        Elly "Mas bem, quem sabe isso não muda em breve"
        Elly "Você ter desabafado comigo pelo menos mostra que você é um ser humano"
        show elly interessada at right
        Elly "Eu sou grata, Adrian"
        hide elly
        with dissolve
        ">Elly deu um sorriso"
        play sound "audio/passos.mp3"
        ">E em seguida foi para seu quarto"
        "..."
        "Que porra eu acabei de fazer... ?"
        "Me abrindo com alguém..."
        "Acho que eu vou dormir"

        scene black
        with dissolve
        stop music fadeout 1.5
        "..."
        "Isso foi estranho"
        "Eu... me sinto estranho..."

        scene bg_adriancama
        play music "audio/bgm_adrian.mp3"
        with dissolve
        "Eu me abri com alguém..."
        "Com uma mulher de todas as pessoas"
        "Eu achei que desde que... aquilo aconteceu..."
        "Eu nunca mais faria amizade com outras mulheres que não fossem a Nana"
        scene bg_adrianroupa
        "E ela sabe que eu matei aquele cara... e ainda decide ficar aqui comigo"
        "Eu..."
        scene bg_sonho
        with dissolve
        "Eu me sinto uma criança de novo"
        "Não puro, mas..."
        "Eu sinto que agora eu posso ser útil pra algo"
        "Realmente, o futuro se molda de acordo com nossas ações"
        "Se eu não tivesse falado com ela"
        "Eu não teria feito essa descoberta..."
        "..."
        scene black
        with dissolve
        "Amanhã é um dia novo"
        stop music fadeout 1.5
        "Vem diabo, vem dançar comigo"

        scene bg_diaseguinte
        pause

        scene bg_quarto
        play music "audio/bgm_mrsshopper.mp3"
        with dissolve

        "Mais um dia"
        "A Elly foi trabalhar"
        "Eu já sei o que vou fazer hoje"
        "Vou esperar a noite chegar"

        menu:
            "O que eu faço pra passar o tempo?"

            "Assistir anime":
                scene bg_momochan
                play music "audio/bgm_momochan.mp3"
                with dissolve
                "Mais um episódio de Momo-Chan"
                "Faltam mais 112 episódios"
                "..."
                "Tem muito fanservice..."
                "Esse episódio é muito diferente do resto da temporada"
                "Essa temporada tem um estilo mais sombrío"
                "Mas esse episódio tem muito mais piadas"
                "Eu não gostei muito dele dar foco pra outra personagem na primeira metade"
                "Eu queria ver a Momo-Chan"
                "Mas as músicas estão bem melhores"
                "Não vou mentir"
                "O estilo de arte claramente evoluíu"
                stop music fadeout 1.5
                "Vou ver mais alguns episódios até a noite chegar"
                jump finalnormal

            "Voltar a dormir":
                "Bem, eu não tenho exatamente muita coisa pra fazer"
                "Acho que seria bom voltar a dormir"
                "Eu deveria colocar um alarme, claro"
                "Toda vez que eu durmo eu acabo hibernando"
                "Olá de novo, cama"
                scene black
                with dissolve
                ">Adrian se deita na cama e fecha os olhos"
                "ZzzZzZzzZzZZzzZzZz"
                ">Ele pega no sono..."
                ">..."
                ">Adrian começa a sonhar com ovelhas pulando uma cerca..."
                ">..."
                ">As ovelhas começam a atacar ele!"
                ">Adrian começa a falar durante o sono"
                Adrian "S- SUAS DESGRAÇADAS"
                Adrian "EU TENHO UMA ARMA VIU"
                Adrian "SAIAM, SAAAAIAM"
                Adrian "AAAAHHHHHH"
                ">É um pesadelo!"
                ">As ovelhas odeiam ele!"
                ">Adrian fica quieto e continua sonhando"
                jump finalirma

        label finalnormal:
            scene bg_muro
            play music "audio/ambiente.mp3"
            with fade
            show elly fechada at right
            with easeinright
            Elly "Como eu pensava..."
            show elly incomodada at right
            Elly "Sem dinheiro pra pagar um carro..."
            show elly triste at right
            Elly "Eu vou ter que voltar a pé..."
            Elly "Mas a rua parece tão perigosa..."
            show elly incomodada at right
            Elly "Bem, não é como se eu tivesse escolha..."
            show elly neutra at right
            Elly "Pelo menos eu caminho um pouco"
            play sound "audio/passos2.mp3"
            hide elly
            with dissolve
            ">Elly saiu andando"
            ">..."
            show rosane mascara at right
            with easeinright
            play sound "audio/suspense.mp3"
            ">!!!"

            scene bg_ruaescura
            play music "audio/bgm_starfull.mp3"
            with dissolve

            show elly incomodada at right
            with easeinright
            Elly "..."
            Elly "Eu não sei se é só impressão minha..."
            Elly "Mas eu sinto que eu tô sendo seguida"
            hide elly 
            with dissolve
            ">Elly olha pra trás..."
            ">Não tem ninguém"
            show elly irritada at right
            with dissolve
            Elly "..."
            Elly "Eu tenho certeza de que não é só impressão"
            hide elly
            with dissolve
            play sound "audio/passos2.mp3"
            ">Elly volta a andar"
            ">Ela apressa um pouco o passo"
            Elly "..."
            ">..."
            ">Elly olha pra trás"
            ">..."
            show rosane mascara at right
            with easeinright
            play sound "audio/suspense.mp3"
            play music "audio/bgm_sin.mp3"
            ">!!!"
            hide rosane
            with dissolve
            Elly "Q- quem..."
            ">Elly cai no chão"
            Elly "Quem é você... ?"
            show rosane mascara at right
            with easeinright
            Rosane "Você prefere gatos"
            Rosane "Ou cães?"
            Rosane "Gatos e cães"
            Rosane "Ou nem gatos e nem cães?"
            hide rosane
            with dissolve
            Elly "D- do que você tá falando-"
            show rosane mascara at right
            with easeinright
            Rosane "Eu te fiz uma pergunta"
            Rosane "Vamos, responda"
            hide rosane 
            with dissolve
            Elly "E- eu prefiro..."
            Elly "Gatos..."
            show rosane mascara at right
            with easeinright
            Rosane "..."
            hide rosane
            with dissolve
            ">Rosane tira a máscara"
            show rosane louca at right
            with easeinright
            Rosane "Parabens!"
            Rosane "Agora você tem o direito de ver o meu rosto antes de morrer!"
            hide rosane
            with dissolve
            Elly "E- Eu vou morrer... ?"
            stop music
            Adrian "Até onde eu sei, eu não consenti em relação a isso"
            Elly "Hm!??"
            show rosane irritada2 at right
            with easeinright
            Rosane "Que?"
            Rosane "Quem caralhos é você?"
            hide rosane 
            with dissolve

            $ renpy.movie_cutscene("images/cutscene_adrian2.webm")

            play music "audio/bgm_allmylife.mp3"
            Elly "TRANCA-RUA????"
            Adrian "Que putaria é essa aí?"
            Adrian "Quem é essa menina? Namorada sua?"
            Elly "PARA DE BRINCAR NUMA HORA DESSA"
            show rosane irritada2 at right
            with easeinright
            Rosane "Qual é a da roupa ridícula?"
            show rosane retardada at right
            Rosane "Veio morrer também né?"
            hide rosane
            with dissolve
            Adrian "Ei, levanta chocolate"
            Elly "Ah..."
            ">Elly levanta do chão"
            Adrian "Volta pra casa"
            play sound "audio/passos3.mp3"
            ">Elly sai correndo"
            Adrian "Então, se importa de explicar a situação?"
            show rosane neutra at right
            with easeinright
            Rosane "Você parece ter perdido o juízo"
            Rosane "Aparentemente você bateu a cabeça na infância e não tá racionando bem"
            Rosane "Então deixa eu explicar"
            show rosane louca at right
            Rosane "Eu ia MATAR sua amiga"
            show rosane irritada2 at right
            Rosane "Mas aí você apareceu e me tirou do sério"
            hide rosane
            with dissolve
            Adrian "Foda-se"
            Adrian "Eu quero saber o motivo"
            show rosane irritada at right
            with easeinright
            Rosane "Haja paciência"
            Rosane "Tá bom, você fica no lugar dela"
            ">Rosane puxa uma faca"
            show rosane louca at right
            Rosane "VAI MORRER FILHO DA PUTA"
            hide rosane
            with dissolve
            scene bg_rosanevsadrian
            play sound "audio/revolvercock.mp3"
            with dissolve
            ">Adrian puxou um revólver e uma faca"
            ">Ao mesmo tempo que desviava dos ataques de Rosane"
            Rosane "MORRE DESGRAÇADO, MORRE"
            Adrian "CARALHO... TÁ DE TPM GAROTA???"
            play sound "audio/corte.mp3"
            ">Rosane tenta cortar Adrian furiosamente"
            play sound "audio/corte.mp3"
            ">Ela faz corte atrás de corte, mas Adrian desvia"
            Adrian "TÁ BOM, CHEGA DESSA PUTARIA"
            play sound "audio/revolver.mp3"
            ">Adrian atira com o seu revólver na outra mão..."
            ">Mas erra o tiro..."
            Adrian "MERDA"
            play sound "audio/corte.mp3"
            Rosane "VOCÊ TEM QUE MORRER, POR QUE VOCÊ NÃO MORRE!!!???"
            Adrian "FOI MAL GAROTA, EU NÃO VOU TE DAR UM AUTÓGRAFO"
            Rosane "VOCÊ É UMA PRAGA, EU PRECISO QUE VOCÊ MORRA AGORA"
            play sound "audio/corte.mp3"
            ">Adrian corta com a sua faca"
            ">E faz um pequeno corte no peito de Rosane"
            Adrian "VADIA, VOCÊ É LOUCA"
            Adrian "SE VOCÊ FOSSE A ÚLTIMA MULHER DO MUNDO, EU COMEÇARIA A TRANSAR COM ANIMAIS"
            Rosane "AGORA VOCÊ TÁ FUDIDO"
            play sound "audio/corte.mp3"
            ">Rosane lança mais um corte"
            ">Erra"
            play sound "audio/corte.mp3"
            ">Lança outro"
            ">Erra de novo"
            play sound "audio/corte.mp3"
            "Lança outro"
            scene bg_ruaescura
            play sound "audio/facada.mp3"
            stop music
            ">..."
            show rosane louca at right
            with easeinright
            Rosane "HAHAHAHAHAHAHAAHHAHAHAHAHAHAHA!!!"
            hide rosane
            with dissolve
            play sound "audio/facadas.mp3" volume 2.5
            ">........."
            Adrian "P- porra..."
            scene black
            $ renpy.movie_cutscene("images/cutscene_adrian3.webm")
            "Eu tô morto... ?"
            "O que aconteceu?"
            "Eu perdi a consciência?"
            "Eu tô..."
            play sound "audio/lostsoul1.mp3"
            unknown "Você precisa de mais experiência"
            play sound "audio/lostsoul2.mp3"
            unknown "Precisa ficar mais forte e mais ágil"
            play sound "audio/lostsoul3.mp3"
            unknown "É preciso melhorar bastante"
            play sound "audio/lostsoul4.mp3"
            unknown "Eu vou mostrar como se usa sua verdadeira força"
            scene bg_ruaescura
            $ renpy.movie_cutscene("images/cutscene_adrian4.webm")

            play music "audio/bgm_nightreaper.mp3"
            ">Adrian se levanta do chão, todo ensanguentado"
            ">Ele levou várias facadas, mas se levantou como se nada tivesse acontecido"
            show rosane retardada at right
            with easeinright
            Rosane "E- Eu devo estar alucinando..."
            show rosane louca at right
            Rosane "VOCÊ AINDA TÁ VIVO???"
            hide rosane
            with dissolve
            Adrian "Você é uma mulher muito atrevida"
            Adrian "Vai se ARREPENDER"
            Adrian "..."
            play sound "audio/correndo2.mp3"
            ">Adrian corre na direção de Rosane"
            play sound "audio/facada.mp3"
            ">E esfaqueia ela"
            Rosane "O- O que-"
            play sound "audio/soco.mp3"
            ">Ele dá um soco em Rosane"
            play sound "audio/socosconsecutivos.mp3" loop
            ">E começa a socar mais"
            ">De novo, e de novo, e de novo..."
            ">Ele não para"
            play sound "audio/socosrapidos.mp3" loop
            ">E ele soca ainda mais rápido"
            Rosane "IRMAAAAAAAAAAAA"
            stop loop
            play sound "audio/facada.mp3"
            ">Ele esfaqueia ela de novo"
            play sound "audio/revolver.mp3"
            ">E atira nela"
            play sound "audio/revolver.mp3"
            ">E atira nela de novo"
            play sound "audio/revolver.mp3"
            ">De novo"
            ">A essa ponto ela já morreu"
            play sound "audio/socosrapidos.mp3" loop
            ">Mas ele continua socando"
            ">Sem parar"
            ">É como se algo tivesse possuído ele"
            Adrian "AAAAAAAAAAAAAAHHHHHHHHHHHHHHHHHH"
            ">Ele soca mais"
            ">E mais, e mais, e mais..."
            ">As mãos dele já estão totalmente sujas de sangue"
            stop loop
            play sound "audio/revolver.mp3"
            ">Um tiro"
            play sound "audio/revolver.mp3"
            ">Dois tiros"
            play sound "audio/revolver.mp3"
            ">Três tiros"
            Adrian "VOCÊ TÁ MORTA"
            Adrian "EU TÔ VIVO"
            Adrian "QUEIME NO INFERNO"
            play sound "audio/soco.mp3"
            ">Adrian soca o corpo"
            Adrian "UMA ASSASSINA MORREU"
            play sound "audio/soco.mp3"
            ">Adrian soca de novo"
            Adrian "E FOI PARA O INFERNO"
            play sound "audio/soco.mp3"
            ">Outro soco..."
            Adrian "ABRACE O CAPETA, DESGRAÇADA"
            stop music
            play sound "audio/nightreaperend.mp3"
            ">Ele termina..."
            ">Ela está morta."
            scene black
            $ renpy.movie_cutscene("images/cutscene_adrian3.webm")
            "..."
            "..........."
            Elly "ADRIAN"
            scene bg_sofa
            play music "audio/bgm_watchingthestars.mp3"
            with dissolve
            show elly irritada at right
            with easeinright
            Elly "Acorda, garoto"
            Adrian "O- Onde eu tô..."
            Adrian "Quem sou eu?"
            Adrian "Quem é você?"
            show elly fechada at right
            Elly "Deixa de ser palhaço"
            show elly irritada at right
            Elly "Eu ouvi tiros... então decidi voltar"
            show elly neutra at right
            Elly "E quando eu voltei... a mulher tava morta"
            Elly "E você também parecia..."
            show elly incomodada at right
            Elly "O que diabos aconteceu ali... ?"
            Adrian "Eu fui levar ela pra uma festa e vieram uns traficantes e deram um tiros em nós dois"
            Adrian "Isso que aconteceu"
            stop music fadeout 1.5
            show elly irritada at right
            Elly "Para de graça"
            Elly "Eu fiquei muito preocupada com você"
            show elly triste at right
            Elly "Eu te trouxe de volta pra casa sozinha"
            play music "audio/bgm_sharpobjects.mp3"
            Elly "Eu até chorei"
            show elly irritada at right
            Elly "Você é um arruaceiro"
            Adrian "Você... chorou por mim?"
            show elly fechada2 at right
            Elly "Sim, acho que é lógico"
            Elly "Se eu ligo pra você, é normal"
            Adrian "E você me enfaixou também?"
            show elly neutra at right
            Elly "Sabe, se eu te levasse pro hospital, seria meio difícil de explicar o revólver e a faca"
            Adrian "Acho que é justo"
            show elly interessada at right
            Elly "Adrian..."
            hide elly
            with dissolve
            ">Elly se aproxima mais de Adrian"
            ">E se curva um pouco pra frente, fechando os olhos"
            Adrian "E- Eu..."
            ">Adrian, mesmo perdido, faz o mesmo"
            scene bg_beijo
            with dissolve
            Adrian "..."
            Elly "..."
            ">Os dois se beijam"
            ">A demonstração de afeto de Adrian por Elly concedeu a ela a certeza de que Adrian é humano"
            ">É a primeira vez que Adrian, um homem criado pelo ódio e discriminação, beija outra pessoa de maneira sincera"
            ">Ele não tem certeza do que é esse sentimento, mas ele o chama de amor"
            scene bg_sofa
            with dissolve
            Adrian "..."
            Adrian "Ehhhh... eu-"
            show elly fechada at right
            with dissolve
            Elly "Bem..."
            Elly "Nada mais justo para a pessoa que me salvou"
            Adrian "Ei, eu não sou seu príncipe porra"
            show elly fechada2 at right
            Elly "Ah, não se preocupe, eu prefiro me matar do que ser sua princesa"
            show elly neutra at right
            Elly "Mas você me provou que é um ser humano, e não uma ralé qualquer"
            Elly "Então... você merece, Adrian"
            Adrian "Hm..."
            "Eu tô prestes a ter um ataque cardíaco"
            "Eu... fui beijado"
            "Eu acho que..."
            "Tá, ALGUMAS mulheres são boas"
            Adrian "Acho que ser bom realmente paga"
            show elly fechada at right
            Elly "Eu não vou te beijar toda vez que você arrumar a casa, por sinal"
            Elly "Isso é o mínimo"
            Adrian "EI EU SEI"
            show elly neutra at right
            Elly "Vou cozinhar algo"
            play sound "audio/passos.mp3"
            hide elly
            with dissolve
            ">Elly se dirige até a cozinha"
            Adrian "..."
            Adrian "Dessa vez eu fui gigante, hein"
            scene black
            with dissolve
            ">Adrian foi até o seu quarto e sentou na cama"
            ">E começou a refletir sobre tudo"
            ">Foram dias extremamente caóticos"
            ">Mas ele agora sabe quem ele é"
            stop music
            $ renpy.movie_cutscene("images/cutscene_adrian5.webm")
            scene bg_titlecardchapter2
            with dissolve
            pause
            return

        label finalirma:
            scene bg_ruairma
            play music "audio/bgm_worldofblue.mp3"
            with dissolve

            show irma confusa at right
            with easeinright
            Irma "É rapaz..."
            Irma "Quem tem cavalo, não anda à pé"
            Irma "Eu passei o dia todinho passeando"
            Irma "E pior que eu nem me encontrei com aqueles patetas"
            Irma "Tô morta de cansada"
            show irma feliz2 at right
            Irma "Mas foi um exercício bom demais"
            Irma "Agora eu tenho que voltar pra casa e dar uma limpada no Mandinha"
            Irma "Já faz quase 1 mês que eu não faço uma manutenção nele"
            play sound "audio/passos2.mp3"
            hide irma
            with dissolve
            ">Irma continua caminhando"
            ">Ela está bem cansada de tanto andar"

            scene bg_muroirma
            with dissolve

            show elly fechada at right
            with easeinright
            Elly "Como eu pensava..."
            show elly incomodada at right
            Elly "Sem dinheiro pra pagar um carro..."
            show elly triste at right
            Elly "Eu vou ter que voltar a pé..."
            Elly "Mas a rua parece tão perigosa..."
            show elly incomodada at right
            Elly "Bem, não é como se eu tivesse escolha..."
            show elly neutra at right
            Elly "Pelo menos eu caminho um pouco"
            hide elly
            with dissolve
            play sound "audio/passos2.mp3"
            ">Irma corre até Elly, cansada e ofegante"
            Irma "E- EI... *ofegante* MOÇA"
            Irma "VOCÊ VAI VOLTAR SOZINHA MESMO?"
            Irma "D- DEIXA *ofegante* EU TE ACOMPANHAR"
            show elly interessada at right
            with easeinright
            Elly "Quem é você?"
            show irma feliz at flip
            with easeinleft
            show elly neutra at right
            Irma "Meu nome é Irma"
            Irma "Eu tava andando o dia todo..."
            show irma feliz2 at flip
            Irma "Mas eu NÃO VOU DEIXAR VOCÊ VOLTAR SOZINHA NÃO VIU!?"
            Irma "Tem muito louco nessa cidade aqui filha"
            show elly interessada at right
            Elly "Você é gentil, é sempre bom ver alguém com sanidade por aqui"
            Elly "Meu nome é Elly"
            hide elly
            with easeoutright
            hide irma
            with easeoutleft
            stop music
            ba "TE ACHAMOS, IRMA"
            ">É a gangue do Baixo Astral!"
            show irma debochada at flip
            with easeinleft
            Irma "Acho que você zikou o rolê"
            show elly neutra at right
            with easeinright
            Elly "Conhecidos seus?"
            Irma "É, pode se dizer que eu CONHECI eles demais"
            Irma "Bem que eu tava achando que o dia tava muito tranquilo"
            hide elly
            with easeoutright
            hide irma
            with easeoutleft
            play music "audio/bgm_brokenjukebox.mp3"
            ba "AGORA VOCÊ NÃO ESCAPA, AGORA EU VOU TE VENCER"
            show irma confusa at right
            with easeinright
            Irma "Amiga, se afasta um pouquinho, tá?"
            hide irma
            with dissolve
            ">Elly se afasta um pouco"
            Folgado "AGORA O CHEFE CONSEGUE A VINGANÇA DELE"
            show irma feliz at right
            with dissolve
            Irma "Pateta número 2, você tá muito enganado!"
            show irma feliz2 at right
            Irma "Eu tô muito cansada, mas eu ainda tenho gás pra destruir vocês!"
            hide irma
            with dissolve
            ba "CAI DENTRO IRMA, EU VOU TE DESTRUIR"
            ba "GRRAAAAHHHHHH"
            ">Baixo Astral corre na direção de Irma"
            play sound "audio/porradairma.mp3"
            ">E é aparado"
            ba "AAAAAAAAAAAAAAAAHHHHHHHHHHH"
            Folgado "CHEFE"
            of "EU TE PEGO GAROTA-"
            play sound "audio/porradairma.mp3"
            ">..."
            play sound "audio/porradairma.mp3"
            ">......"
            play sound "audio/porradairma.mp3"
            ">.............."
            play sound "audio/porradairma.mp3"
            ">....................."
            show irma feliz at right
            with dissolve
            Irma "Saco vazio não para em pé rapá"
            show irma feliz2 at right
            Irma "VAMO DAR NO PÉ ELLY"
            hide irma
            with dissolve
            play sound "audio/passos3.mp3"
            ">Irma e Elly saem correndo dali"
            ba "A- Ai... maldita... PEGUEM ELA RAPAZES"
            Folgado "E- Eu tô todo quebrado chefe..."
            ba "DÁ UM JEITO"

            scene bg_ruaescurairma
            play music "audio/bgm_starfull.mp3"
            with dissolve
            Irma "*ofegante*"
            Elly "*também ofegante*"
            Elly "Você deve dinheiro pra aqueles caras ou algo assim?"
            Irma "É uma longa história... mas eu não pego dinheiro emprestado não"
            show rosane mascararifle at flip
            with easeinleft
            play sound "audio/suspense.mp3"
            Rosane "Irma... ?"
            hide rosane
            with dissolve
            Irma "R- ROSANE????"
            Elly "Irma... quem é essa mulher?"
            Irma "É... uma amiga minha..."
            Elly "Amiga sua?"
            show rosane mascararifle at flip
            with dissolve
            Rosane "Irma, sai de perto dela"
            Rosane "Ela é minha presa"
            hide rosane
            with dissolve
            Irma "EU NÃO VOU DEIXAR VOCÊ MATAR MAIS NINGUÉM"
            Irma "VAI EMBORA ROSANE"
            show rosane mascararifle at flip
            with dissolve
            Rosane "Irma... eu tô te pedindo de verdade"
            Rosane "Sai de perto dela"
            hide rosane
            with dissolve
            Elly "Irma..."
            stop music
            ba "PARADA AÍ"
            ">O resto da gangue chega"
            play music "audio/bgm_materiallevels.mp3"
            ba "A IRMA É NOSSA RIVAL, VOCÊ NÃO VAI ENCOSTAR NENHUM DEDO NELA"
            Folgado "OUVIU O CHEFE, DÁ NO PÉ GAROTA"
            of "SEM TOCAR NA IRMA"
            Irma "Baixo Astral..."
            show rosane mascararifle at flip
            with dissolve
            Rosane "..."
            Rosane "Quem são vocês?"
            hide rosane
            with dissolve
            ba "Eu sou o Baixo Astral, e QUEM VAI SER MINHA RIVAL SE A IRMA MORRER?"
            ba "ENTÃO SAI DE PERTO DEL-"
            stop music
            play sound "audio/facada.mp3"
            ">..."
            show rosane mascararifle at flip
            with dissolve
            Rosane "Não enche o saco."
            hide rosane
            with dissolve
            Folgado "CHEFE!"
            ">A gangue inteira corre para socorrer o Baixo Astral"
            play music "audio/bgm_starfull.mp3"
            Irma "BAIXO ASTRAL!!!!!!"
            ba "E- Eu tô de boa Irma..."
            Folgado "NÃO FALA CHEFE"
            Folgado "LEVEM O CHEFE PRA UM HOSPITAL"
            Elly "Meu Deus..."
            Irma "ELLY, SAI CORRENDO DAQUI"
            Elly "IRMA, CORRE TAMBÉM"
            play sound "audio/correndo2.mp3"
            ">Elly saiu correndo"
            Irma "ROSANE..."
            show rosane mascararifle at right
            with dissolve
            Rosane "Tá vendo, a minha presa fugiu"
            Rosane "Agora eu tive que providenciar outra"
            hide rosane
            with dissolve
            stop music
            Adrian "Por acaso eu deixei?"
            show rosane mascararifle at right
            with dissolve
            Rosane "Quem é você?"
            hide rosane
            with dissolve
            ">Rosane tira a mascara"
            show rosane irritada2 at right
            with dissolve
            Rosane "Quer tomar uma facada também?"
            hide rosane
            with dissolve
            ">Adrian olha para Rosane"

            $ renpy.movie_cutscene("images/cutscene_adrian2.webm")

            play music "audio/bgm_allmylife.mp3"

            ">Adrian olha para Baixo Astral, no chão, sangrando"
            Adrian "..."
            Adrian "Levem ele pro hospital"
            Folgado "C- CERTO"
            ">A gangue corre, levando o Baixo Astral nos braços"
            ">Enquanto isso, Irma observa tudo sem falar nada, muito assustada"
            ">Adrian olha pra ela"
            Adrian "Quer um autógrafo?"
            Irma "..."
            show rosane irritada2 at right
            with dissolve
            Rosane "Você nem deveria ter o direito de direcionar a palavra a ela"
            hide rosane
            with dissolve
            Adrian "É sua namorada?"
            ">Rosane cora e disfarça"
            show rosane louca at right
            with dissolve
            Rosane "S- SEU IDIOTA"
            Rosane "VOCÊ É UM CASO PERDIDO"
            hide rosane
            with dissolve
            ">Rosane puxa uma faca"
            show rosane louca at right
            with dissolve
            Rosane "VAI MORRER FILHO DA PUTA"
            hide rosane
            with dissolve
            scene bg_rosanevsadrian
            play sound "audio/revolvercock.mp3"
            with dissolve
            ">Adrian puxou um revólver e uma faca"
            ">Ao mesmo tempo que desviava dos ataques de Rosane"
            Rosane "MORRE DESGRAÇADO, MORRE"
            Adrian "CARALHO... TÁ DE TPM GAROTA???"
            ">Enquanto isso, Irma grita"
            Irma "ROSANE, PARA COM ISSO, POR FAVOR"
            Irma "EU TE IMPLORO, PARA"
            ">Os gritos se perdem no meio da luta"
            play sound "audio/corte.mp3"
            ">Rosane tenta cortar Adrian furiosamente"
            play sound "audio/corte.mp3"
            ">Ela faz corte atrás de corte, mas Adrian desvia"
            Adrian "TÁ BOM, CHEGA DESSA PUTARIA"
            play sound "audio/revolver.mp3"
            ">Adrian atira com o seu revólver na outra mão..."
            ">Mas erra o tiro..."
            Adrian "MERDA"
            play sound "audio/corte.mp3"
            Rosane "VOCÊ TEM QUE MORRER, POR QUE VOCÊ NÃO MORRE!!!???"
            Adrian "FOI MAL GAROTA, EU NÃO VOU TE DAR UM AUTÓGRAFO"
            Rosane "VOCÊ É UMA PRAGA, EU PRECISO QUE VOCÊ MORRA AGORA"
            Rosane "MINHA AMIGA VAI VER VOCÊ MORRENDO COM OS PRÓPRIOS OLHOS"
            Adrian "DESCULPA MENINAS, EU FAÇO O TIPO MAIS MONOGÂMICO"
            play sound "audio/corte.mp3"
            ">Adrian corta com a sua faca"
            ">E faz um pequeno corte no peito de Rosane"
            Adrian "VADIA, VOCÊ É LOUCA"
            Adrian "SE VOCÊ FOSSE A ÚLTIMA MULHER DO MUNDO, EU COMEÇARIA A TRANSAR COM ANIMAIS"
            Rosane "AGORA VOCÊ TÁ FUDIDO"
            play sound "audio/corte.mp3"
            ">Rosane lança mais um corte"
            ">Erra"
            play sound "audio/corte.mp3"
            ">Lança outro"
            ">Erra de novo"
            play sound "audio/corte.mp3"
            "Lança outro"
            scene bg_ruaescurairma
            play sound "audio/facada.mp3"
            stop music
            ">..."
            show rosane louca at right
            with easeinright
            Rosane "HAHAHAHAHAHAHAAHHAHAHAHAHAHAHA!!!"
            hide rosane
            with dissolve
            play sound "audio/facadas.mp3" volume 2.5
            ">........."
            Irma "ROSANE!!!!!!"
            Adrian "P- porra..."
            scene black
            $ renpy.movie_cutscene("images/cutscene_irma5.webm")
            ">As vozes abafadas de Irma e Rosane podem ser ouvidas"
            Irma "GAROTO... GAROTO LEVANTA"
            Rosane "MAIS UM PRA LISTA"
            Irma "VOCÊ É UMA PSICOPATA"
            scene bg_ruaescurairma
            with dissolve
            Irma "VOCÊ É TUDO DE ERRADO QUE EXISTE COM O MUNDO"
            Irma "VOCÊ NÃO É MINHA MELHOR AMIGA, VOCÊ É UMA COISA QUE POSSUÍU ELA"
            Irma "EU TE ODEIO"
            show rosane neutra at right
            with dissolve
            Rosane "Irma..."
            hide rosane
            with dissolve
            Irma "VOCÊ MATA TUDO NO SEU CAMINHO"
            Irma "ENTÃO ME MATA TAMBÉM"
            Irma "ME MATA AGORA"
            show rosane irritada2 at right
            Rosane "Não Irma... eu não posso fazer isso..."
            hide rosane
            with dissolve
            play music "audio/bgm_nightreaper.mp3"
            ">Adrian se levanta do chão, todo ensanguentado"
            ">Ele levou várias facadas, mas se levantou como se nada tivesse acontecido"
            Irma "E- ELE TÁ VIVO"
            show rosane retardada at right
            with easeinright
            Rosane "E- Eu devo estar alucinando..."
            show rosane louca at right
            Rosane "VOCÊ AINDA TÁ VIVO???"
            hide rosane
            with dissolve
            Adrian "Você é uma mulher muito atrevida"
            Adrian "Vai se ARREPENDER"
            Adrian "..."
            play sound "audio/correndo2.mp3"
            ">Adrian corre na direção de Rosane"
            play sound "audio/facada.mp3"
            ">E esfaqueia ela"
            Rosane "O- O que-"
            Irma "R- Rosane..."
            play sound "audio/soco.mp3"
            ">Ele dá um soco em Rosane"
            play sound "audio/socosconsecutivos.mp3" loop
            ">E começa a socar mais"
            ">De novo, e de novo, e de novo..."
            ">Ele não para"
            scene bg_irmachocada
            with dissolve
            ">Irma observa tudo, extremamente chocada"
            Irma "Rosane..."
            play sound "audio/socosrapidos.mp3" loop
            ">Adrian soca ainda mais rápido"
            Rosane "IRMAAAAAAAAAAAA"
            Irma "ROSANE!!!"
            stop loop
            play sound "audio/facada.mp3"
            ">Ele esfaqueia ela de novo"
            play sound "audio/revolver.mp3"
            ">E atira nela"
            play sound "audio/revolver.mp3"
            ">E atira nela de novo"
            play sound "audio/revolver.mp3"
            ">De novo"
            ">A essa ponto ela já morreu"
            play sound "audio/socosrapidos.mp3" loop
            ">Mas ele continua socando"
            ">Sem parar"
            ">É como se algo tivesse possuído ele"
            scene bg_ruaescurairma
            with dissolve
            Adrian "AAAAAAAAAAAAAAHHHHHHHHHHHHHHHHHH"
            ">Ele soca mais"
            ">E mais, e mais, e mais..."
            ">As mãos dele já estão totalmente sujas de sangue"
            stop loop
            play sound "audio/revolver.mp3"
            ">Um tiro"
            play sound "audio/revolver.mp3"
            ">Dois tiros"
            play sound "audio/revolver.mp3"
            ">Três tiros"
            Adrian "VOCÊ TÁ MORTA"
            Adrian "EU TÔ VIVO"
            Adrian "QUEIME NO INFERNO"
            play sound "audio/soco.mp3"
            ">Adrian soca o corpo"
            Adrian "UMA ASSASSINA MORREU"
            play sound "audio/soco.mp3"
            ">Adrian soca de novo"
            Adrian "E FOI PARA O INFERNO"
            play sound "audio/soco.mp3"
            ">Outro soco..."
            Adrian "ABRACE O CAPETA, DESGRAÇADA"
            stop music
            play sound "audio/nightreaperend.mp3"
            ">Ele termina..."
            ">Ela está morta."
            Irma "..."
            Adrian "..."
            ">Os dois se olham"
            Adrian "..."
            Adrian "Se quiser prestar uma queixa"
            Adrian "A delegacia é à algumas quadras daqui"
            ">Adrian lentamente perde a consciência"
            Adrian "P- Puts..."
            scene black
            $ renpy.movie_cutscene("images/cutscene_irma5.webm")
            ">..."
            ">..."
            Elly "Adrian"
            Elly "Acorda, Adrian"
            Irma "Sim, acorda, Adrian"
            scene bg_sofa
            with dissolve
            play music "audio/bgm_prediction.mp3"
            show elly interessada at right
            with easeinright
            Elly "Adrian, você tá bem"
            show irma feliz at flip
            with easeinleft
            Irma "Que bom que você tá bem!"
            Adrian "Por que vocês me levaram pra um abrigo de animais?"
            show irma confusa at flip
            show elly neutra at right
            Elly "Abrigo de animais?"
            Irma "Por que?"
            Adrian "Porque tem duas gatas na minha frente"
            show elly irritada at right
            show irma debochada at flip
            Irma "Ele é tão palhaço quanto você me contou"
            Elly "Eu falei que ele é um capeta"
            show elly neutra at right
            Adrian "E você não é aquela menina?"
            Adrian "Não tá brava por eu ter matado sua amiga?"
            show irma triste at flip
            Irma "Não... eu não tô"
            Irma "Alguém tinha que dar conta dela uma hora"
            Irma "Eu só acho que você foi um pouco... violento demais..."
            Adrian "Ah, foi mal"
            show irma feliz2 at flip
            Irma "Eu que ajudei a te trazer de volta, junto da Elly"
            Irma "Você é grandão"
            Elly "O nome dela é Irma, Adrian"
            show elly fechada at right
            Elly "Só não vá tendo ideias estranhas"
            Adrian "QUEM VOCÊ ACHA QUE EU SOU?"
            show elly fechada2 at right
            Elly "Um pobre diabo enfaixado"
            Adrian "Você não me respeita mesmo"
            show elly neutra at right
            show irma debochada at flip
            Irma "Eu me pergunto se o Baixo Astral tá bem..."
            Elly "Ele vai ficar bem"
            show elly irritada at right
            Elly "Inclusive, justiceiro, não faz mais isso"
            Elly "Você vai acabar morrendo com aquela roupa"
            Adrian "Tá bom senhora minha mãe..."
            show irma feliz2 at flip
            show elly neutra at right
            Irma "É melhor mesmo"
            Elly "Eu vou cozinhar"
            hide elly
            with easeoutright
            show irma feliz at flip
            Irma "Ei, me espera! Vamo fazer um strogonoff!"
            hide irma
            with easeoutright
            Adrian "Acho que eu tenho duas amigas agora..."
            Adrian "Tô morto de cansado, tenho que ir pra cama"
            scene black
            with dissolve
            stop music fadeout 1.5
            "Eu fui andando até o meu quarto"
            "Me deitei na cama"
            "E comecei a refletir sobre tudo que aconteceu"
            "Os últimos dias foram uma loucura absurda..."
            "E agora aparentemente eu fiz novas amizades..."
            "Acho que ser uma pessoa boa realmente compensa"
            "Eu finalmente me descobri"
            $ renpy.movie_cutscene("images/cutscene_finalirma.webm")

            scene bg_titlecardchapter2
            with dissolve
            pause
            return
