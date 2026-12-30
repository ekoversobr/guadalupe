# Conteúdo do site da Clínica Guadalupe.
# Edite aqui e rode `python3 _fonte/gerar_site.py` na raiz do repositório.
#
# Campo com None = ainda não informado. O gerador se recusa a rodar e lista
# o que falta enquanto houver campo obrigatório em branco.
# Fonte do que já está preenchido: Código de Cultura e Conduta (02/12/2026).

CLINICA = {
    "nome": "Clínica Guadalupe",
    "tipo": "Clínica de Desenvolvimento Infantil",    # aparece no topo e no Google
    "cnpj": "42.506.895/0001-80",
    "razao_social": "Ingrid Roberta Medeiros Costa Ourem LTDA",
    "cidade": "João Pessoa",
    "uf": "PB",
    "whatsapp": "5583998628610",            # só números, com 55 + DDD. Ex.: "5583999999999"
    "telefone_exibicao": "(83) 99862-8610",   # Ex.: "(83) 99999-9999"
    "rua": "Rua Antônio Justino de Andrade, 169",
    "bairro": "Jardim Oceania",
    "bairro_curto": "Jardim Oceania",
    "cep": "58037-068",
    "rt_rotulo": "Responsável técnica",           # "Responsável técnica" ou "Responsável técnico"
    "rt_nome": "Ingrid Ourem",
    "rt_cargo": "Psicóloga",            # Ex.: "Psicóloga"
    "rt_registro": "CRP 13/7542",         # Ex.: "CRP-13/00000"
    "horario_curto": "Seg a sex, 8h às 19h",
    # Horários para o Google (schema.org). Ex.:
    # [{"dias": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "abre": "08:00", "fecha": "19:00"}]
    "horarios": [{"dias": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "abre": "08:00", "fecha": "19:00"}],
    "url_base": "https://www.clinicaguadalupejpa.com.br/",
    "gtm": "GTM-TLVG8JJH",                # Ex.: "GTM-XXXXXXX" (contêiner da Guadalupe)
    "meta_pixel": None,  # ID numérico do Meta Pixel da Guadalupe (ex.: "123456789012345"). None = nada é renderizado. Preencher quando a Ingrid der acesso ao Gerenciador (item 6).
    "logo": "logo-guadalupe.png",  # logo completo (LPs e compartilhamento)
    "icone": "icone-guadalupe.png",  # só os quadrados (topo e ícone da aba)
    "privacidade_data": "19 de junho de 2026",    # data da política, ex.: "10 de dezembro de 2026"
}

# Página principal (vitrine institucional).
HOME = {
    "titulo_seo": "Clínica de Desenvolvimento Infantil em João Pessoa | Clínica Guadalupe",
    "description": "Psicologia, fonoaudiologia, terapia ocupacional, psicopedagogia e mais para crianças no Jardim Oceania, João Pessoa. Agende pelo WhatsApp.",
    "h1": "Clínica de Desenvolvimento Infantil em João Pessoa",
    "lead": "Psicologia, fonoaudiologia, terapia ocupacional, psicopedagogia e outras áreas em um só lugar, no Jardim Oceania. Fale com a equipe pelo WhatsApp e agende a avaliação.",
    "sobre": [
        "A Clínica Guadalupe reúne profissionais de diferentes áreas para acompanhar o desenvolvimento da criança, com acolhimento e escuta da família.",
        "Quando a criança é acompanhada por mais de uma área, os profissionais conversam entre si para o cuidado seguir no mesmo rumo.",
    ],
}

# Landing page principal de leads (destino padrão das campanhas): /avaliacao/
LP_PRINCIPAL = {
    "slug": "avaliacao",
    "h1": "Agende a avaliação do seu filho",
    "sub": "Conte o que você procura e a equipe da Guadalupe responde pelo WhatsApp.",
    "description": "Agende a avaliação do seu filho na Clínica Guadalupe, clínica de desenvolvimento infantil no Jardim Oceania, João Pessoa.",
}

# Fotos do espaço e de atendimentos (em assets/fotos/). Fotos com crianças e profissionais
# só com autorização da família e do profissional (Código de Cultura, regras 094 e 098):
# a clínica pede autorização a cada consulta (confirmado pelo Josenildo em 2026-12-16).
# Não usar foto em que apareça nome ou dado que identifique a criança.
FOTO_TOPO = ("fotos/atendimento-leitura.webp", "Profissional da Clínica Guadalupe em atividade de leitura com uma criança")
FOTOS = [
    ("fotos/fachada.webp", "Fachada da Clínica Guadalupe com estacionamento e vagas acessíveis", "Fachada"),
    ("fotos/atendimento-letras.webp", "Profissional e criança em atividade com letras na mesa", "Atividade com letras"),
    ("fotos/recepcao.webp", "Recepção da Clínica Guadalupe", "Recepção"),
    ("fotos/atendimento-parede-escalada.webp", "Profissional e criança comemorando junto à parede de escalada", "Atendimento na sala de escalada"),
    ("fotos/sala-atendimento-infantil.webp", "Sala de atendimento com armários coloridos e brinquedos", "Sala de atendimento"),
    ("fotos/sala-parede-escalada.webp", "Sala com parede de escalada e mesa infantil", "Sala com parede de escalada"),
    ("fotos/atendimento-mesa.webp", "Profissional acompanhando uma criança em atividade na mesa", "Atividade na mesa"),
    ("fotos/sala-integracao-sensorial.webp", "Sala com balanço, rede e escada suspensos", "Sala com balanços e escada"),
    ("fotos/consultorio.webp", "Consultório com mesa, cadeiras e estante", "Consultório"),
    ("fotos/recepcao-balcao.webp", "Recepção da Clínica Guadalupe, com balcão de atendimento e poltronas de espera", "Recepção e espera"),
    ("fotos/sala-colorida.webp", "Sala de atendimento infantil com armários coloridos, mesa e jogos", "Sala colorida"),
    ("fotos/sala-ludica.webp", "Sala lúdica com parede de escalada e mesa infantil", "Sala lúdica"),
]

# Depoimentos em vídeo (YouTube Shorts do canal da clínica). Famílias com
# autorização de imagem (os mesmos vídeos já publicados no Instagram da clínica).
# Legendas sem promessa de cura ou resultado (Código, cap. 12, regra 100).
# Formato: (id_do_youtube, legenda).
DEPOIMENTOS = [
    ("zr3ZKWCzbew", "Depoimento — mãe do Vicente"),
    ("ANGxxvsGUjM", "Depoimento — família do Fábio"),
    ("7ZkT6FHQdm0", "Rastreio ocular, parte da avaliação"),
    # ("ID_DA_MICHELE", "Depoimento — Michele"),  # aguardando link completo
]

# Foto da seção "Onde estamos" (fachada em alta resolução).
FOTO_CONTATO = ("fotos/fachada-hd.webp", "Fachada da Clínica Guadalupe, com estacionamento e vagas acessíveis")

# "Para quem é" da página principal: motivos comuns para procurar a clínica.
PARA_QUEM = [
    ("Fala e comunicação", "A criança demora a falar, troca sons ou tem dificuldade de se expressar."),
    ("Comportamento e emoções", "Birras intensas, medos, ansiedade ou dificuldade de se relacionar."),
    ("Escola e aprendizagem", "Dificuldade na leitura, na escrita, na matemática ou na atenção."),
    ("Autonomia e sentidos", "Dificuldade para comer, se vestir ou lidar com barulhos e texturas."),
]

# Etapas do "Como funciona" da página principal.
ETAPAS = [
    ("Chame no WhatsApp", "Conte o que você busca para a criança. A equipe responde no horário de atendimento."),
    ("Marque a avaliação", "A equipe encontra o melhor horário para a família."),
    ("Avaliação com a equipe", "Na avaliação, o profissional explica as opções e os próximos passos para o caso."),
]

# Equipe (nomes e registros enviados pela clínica em 07/12/2026). Aparece na página
# principal e, em cada serviço, na seção "Quem atende". Saiu da clínica = tirar daqui.
# Foto opcional: "foto": "fotos/equipe-<nome>.webp" (quadrada, 240 px), só com autorização
# do profissional (Código, regra 098) e enviada pela clínica.
EMERSON = {"nome": "Emerson Serafim Galdino Monteiro", "cargo": "Médico psiquiatra", "registro": "CRM 10431"}
INGRID = {"nome": "Ingrid Ourem", "cargo": "Psicóloga", "registro": "CRP 13/7542", "foto": "fotos/equipe-ingrid-ourem.webp"}
LUIZ = {"nome": "Luiz Felipe Duarte dos Santos", "cargo": "Médico clínico geral", "registro": "CRM 15657"}
RENATA = {"nome": "Renata Dias de Araújo Pereira", "cargo": "Psicopedagoga", "registro": "ABPP 2394-25"}
THAINA = {"nome": "Thainá Fernanda Costa", "cargo": "Psicóloga", "registro": "CRP 13/9991"}
AMANDA = {"nome": "Amanda Kathleen Lima Pereira", "cargo": "Fonoaudióloga", "registro": "CRFa 4-15040", "foto": "fotos/equipe-amanda-kathleen.webp"}
EQUIPE = [INGRID, THAINA, AMANDA, RENATA, LUIZ, EMERSON]

# Serviços: cada um vira uma página (rascunho de texto; quais viram LP de campanha: a definir) em /<slug>/ e pode ser usado como sitelink.
# Modelo (copie, preencha e tire o #):
# {"slug": "fonoaudiologia", "nome": "Fonoaudiologia", "servico_msg": "fonoaudiologia",
#  "h1": "Fonoaudiologia infantil em João Pessoa",
#  "sub": "Frase curta sobre o serviço, sem promessa de resultado.",
#  "description": "Fonoaudiologia infantil em João Pessoa. Agende a avaliação na Clínica Guadalupe pelo WhatsApp."},
# Serviço pausado: "ativo": False. Ele some do site inteiro e o endereço passa a levar à
# página principal. Para voltar, apague a linha "ativo" e gere de novo.
TODOS_SERVICOS = [
    {"slug": "avaliacao-desenvolvimento-infantil-joao-pessoa", "foto": ("fotos/servico-terapia-ocupacional.webp", "Profissional e criança comemorando junto à parede de escalada"), "cor": "azul",
     "nome": "Avaliação do desenvolvimento e TEA", "servico_msg": "avaliação do desenvolvimento (TEA)",
     "h1": "Avaliação do desenvolvimento infantil e de TEA em João Pessoa",
     "sub": "Para a família que percebe atraso na fala, pouco contato visual, dificuldade de interação ou comportamentos repetitivos. Profissionais de áreas diferentes avaliam a criança juntos, com um olhar integrado.",
     "description": "Avaliação do desenvolvimento infantil e de TEA (autismo) em João Pessoa, com equipe multiprofissional. Agende na Clínica Guadalupe, Jardim Oceania.",
     # --- LP completa (rascunho; revisar com a equipe da clínica, regra 102) ---
     "nota_sinais": "Sinais como estes não fecham um diagnóstico. Eles mostram que vale conversar com profissionais:",
     "sinais": [
         "Fala poucas palavras para a idade ou deixou de falar palavras que já dizia",
         "Pouco contato visual ou não atende quando é chamada pelo nome",
         "Prefere brincar sozinha ou tem dificuldade de interagir com outras crianças",
         "Movimentos repetitivos, apego forte a rotinas ou interesses muito restritos",
         "Reações intensas a barulhos, texturas, roupas ou mudanças na rotina",
         "A escola ou o pediatra sugeriram uma avaliação",
     ],
     "como": [
         ("Chame no WhatsApp", "Conte o que você percebe no desenvolvimento da criança. A equipe tira suas dúvidas e explica como funciona a avaliação."),
         ("Avaliação com a equipe", "Profissionais de áreas diferentes conversam com a família e observam como a criança brinca, se comunica e se relaciona."),
         ("Devolutiva", "A equipe explica o que observou e orienta os próximos passos. Quando indicado, a família recebe o laudo."),
     ],
     "faq": [
         ("Com que idade dá para avaliar?", "Não é preciso esperar uma idade certa. Se algo no desenvolvimento preocupa, vale agendar a avaliação."),
         ("A avaliação já dá o diagnóstico?", "O diagnóstico depende do conjunto da avaliação e é feito pelos profissionais habilitados. A equipe explica cada etapa antes de começar."),
         ("Por que várias áreas?", "Fala, comportamento, aprendizagem e sensorialidade se influenciam. Quando as áreas avaliam juntas, a família recebe uma visão mais completa da criança."),
     ],
     },
    {"slug": "terapia-aba-joao-pessoa", "foto": ("fotos/atendimento-mesa.webp", "Profissional acompanhando uma criança em atividade na mesa"), "cor": "azul",
     "nome": "Terapia ABA", "servico_msg": "terapia ABA",
     "h1": "Terapia ABA infantil em João Pessoa",
     "sub": "A Análise do Comportamento Aplicada (ABA) é uma abordagem baseada em evidências para desenvolver comunicação, autonomia e habilidades sociais da criança, muito usada no cuidado do autismo (TEA). O trabalho é individualizado e feito junto com a família.",
     "description": "Terapia ABA infantil (Análise do Comportamento Aplicada) em João Pessoa, no cuidado do autismo (TEA). Agende na Clínica Guadalupe, Jardim Oceania, pelo WhatsApp.",
     # --- LP completa (rascunho; revisar com a equipe da clínica, regra 102) ---
     "nota_sinais": "A terapia ABA costuma ser indicada quando a família ou a escola percebem situações como estas:",
     "sinais": [
         "Diagnóstico ou suspeita de autismo (TEA) com indicação de intervenção",
         "Dificuldade de comunicação, de linguagem ou de se fazer entender",
         "Dificuldade de interagir e de brincar com outras crianças",
         "Comportamentos repetitivos ou muita dificuldade com mudanças na rotina",
         "Birras intensas, agitação ou comportamentos que atrapalham o dia a dia",
         "Dificuldade com a autonomia: alimentação, higiene, sono ou vestir-se",
     ],
     "como": [
         ("Chame no WhatsApp", "Conte o que você busca para a criança. A equipe tira suas dúvidas e explica como funciona a terapia ABA."),
         ("Avaliação", "O profissional conversa com a família, conhece a criança e define, junto com vocês, os objetivos do acompanhamento."),
         ("Plano individualizado", "O trabalho é montado para a criança e revisado ao longo do tempo, com orientação à família para o dia a dia."),
     ],
     "faq": [
         ("O que é a terapia ABA?", "ABA é a sigla de Análise do Comportamento Aplicada. É uma abordagem que usa atividades estruturadas e brincadeiras para desenvolver comunicação, autonomia e habilidades sociais, com objetivos definidos para cada criança."),
         ("A ABA é só para autismo?", "A ABA é bastante usada no cuidado do autismo (TEA), mas também pode ajudar em outras dificuldades de comportamento e de aprendizagem. A indicação é definida na avaliação."),
         ("A família participa?", "Sim. A orientação à família é parte do trabalho, para dar continuidade aos objetivos em casa e na escola."),
     ],
     },
    {"slug": "modelo-denver-joao-pessoa", "foto": ("fotos/servico-psicologia.webp", "Profissional em atividade lúdica com uma criança"), "cor": "rosa",
     "nome": "Modelo Denver", "servico_msg": "Modelo Denver",
     "h1": "Modelo Denver (ESDM) para crianças em João Pessoa",
     "sub": "O Modelo Denver (ESDM) é uma abordagem de intervenção precoce para crianças pequenas com autismo (TEA), feita por meio da brincadeira e das rotinas do dia a dia, estimulando comunicação, interação e desenvolvimento, com a família por perto.",
     "description": "Modelo Denver (ESDM), intervenção precoce no autismo (TEA) para crianças pequenas em João Pessoa. Agende na Clínica Guadalupe, Jardim Oceania, pelo WhatsApp.",
     # --- LP completa (rascunho; revisar com a equipe da clínica, regra 102) ---
     "nota_sinais": "O Modelo Denver costuma ser indicado para crianças pequenas quando a família percebe sinais como estes:",
     "sinais": [
         "Diagnóstico ou suspeita de autismo (TEA) na primeira infância",
         "Pouco contato visual ou pouca resposta quando é chamada pelo nome",
         "Atraso na fala ou na comunicação para a idade",
         "Dificuldade de brincar, de imitar e de interagir com adultos e outras crianças",
         "Pouca partilha de interesse (apontar, mostrar, olhar junto)",
         "Interesses restritos ou movimentos repetitivos",
     ],
     "como": [
         ("Chame no WhatsApp", "Conte a idade e o que você percebe no desenvolvimento da criança. A equipe explica como funciona o Modelo Denver."),
         ("Avaliação", "O profissional observa como a criança brinca, se comunica e se relaciona, e conversa com a família sobre os objetivos."),
         ("Intervenção pela brincadeira", "O trabalho acontece em atividades lúdicas e nas rotinas do dia a dia, com a família participando para dar continuidade em casa."),
     ],
     "faq": [
         ("O que é o Modelo Denver?", "É uma abordagem de intervenção precoce (também chamada ESDM, Early Start Denver Model) pensada para crianças pequenas com autismo, que usa a brincadeira e as rotinas para estimular comunicação, interação e desenvolvimento."),
         ("Para que idade é indicado?", "O Modelo Denver foi desenvolvido para a primeira infância. A indicação e a idade adequada são definidas na avaliação com a equipe."),
         ("Precisa de diagnóstico fechado?", "Não é preciso esperar um diagnóstico fechado para avaliar. A equipe orienta a família sobre o melhor caminho a partir da avaliação."),
     ],
     },
    {"slug": "psicologia-infantil-joao-pessoa", "foto": ("fotos/servico-psicologia.webp", "Psicóloga em atividade com uma criança na mesa, com brinquedos"), "cor": "rosa", "nome": "Psicologia infantil", "servico_msg": "psicologia",
     "h1": "Psicologia infantil em João Pessoa",
     "sub": "Cuida das emoções e do comportamento da criança: ansiedade, medos, birras intensas, agressividade, isolamento ou dificuldade de se relacionar. O atendimento usa brincadeiras e jogos, com orientação à família.",
     "description": "Psicologia infantil em João Pessoa. Agende na Clínica Guadalupe, Jardim Oceania, pelo WhatsApp.",
     # --- LP completa (rascunho; revisar com a profissional da área) ---
     "sinais": [
         "Medos ou ansiedade que atrapalham a rotina, o sono ou a ida à escola",
         "Birras muito intensas, agressividade ou irritação frequente",
         "Isolamento, timidez excessiva ou dificuldade de fazer amigos",
         "Mudança de comportamento depois de separação, luto, mudança de casa ou de escola",
         "Dificuldade de se separar dos pais ou de lidar com frustrações",
         "Queixas da escola sobre comportamento ou convivência",
     ],
     "como": [
         ("Chame no WhatsApp", "Conte o que está acontecendo. A equipe tira suas dúvidas e marca o melhor horário."),
         ("Avaliação", "Primeiro a psicóloga conversa com a família. Depois conhece a criança, com brincadeiras e jogos."),
         ("Acompanhamento", "A psicóloga explica os próximos passos e orienta a família ao longo do cuidado."),
     ],
     "faq": [
         ("A família participa do atendimento?", "Sim. Além das sessões com a criança, a família recebe orientação para lidar com as situações do dia a dia."),
         ("Como é a primeira consulta?", "É uma conversa com os responsáveis para entender a história e o que preocupa. Depois a psicóloga conhece a criança e explica como pode ser o acompanhamento."),
     ],
     "equipe": [INGRID, THAINA],
     },
    {"slug": "fonoaudiologia-infantil-joao-pessoa", "foto": ("fotos/servico-fonoaudiologia.webp", "Profissional em atividade com jogo de letras com uma criança"), "cor": "verde", "nome": "Fonoaudiologia infantil", "servico_msg": "fonoaudiologia",
     "h1": "Fonoaudiologia infantil em João Pessoa",
     "sub": "Para a criança que demora a falar, troca sons, gagueja ou tem dificuldade de se expressar e de entender. Também cuida da mastigação, da deglutição e da respiração.",
     "description": "Fonoaudiologia infantil em João Pessoa. Agende na Clínica Guadalupe, Jardim Oceania, pelo WhatsApp.",
     # --- LP completa (rascunho; revisar com a profissional da área) ---
     "sinais": [
         "Fala poucas palavras para a idade ou demora a formar frases",
         "Troca, omite ou distorce sons (por exemplo, \"tasa\" em vez de \"casa\")",
         "Gagueira ou fala com muitas pausas e repetições",
         "Dificuldade de entender o que dizem ou de seguir instruções simples",
         "Respira pela boca, baba muito ou tem dificuldade para mastigar e engolir",
         "Queixas da escola sobre fala, leitura ou escrita",
     ],
     "como": [
         ("Chame no WhatsApp", "Conte o que você percebe na fala da criança. A equipe tira suas dúvidas e marca o melhor horário."),
         ("Avaliação", "A fonoaudióloga conversa com a família sobre a história da criança. Depois avalia a fala, a linguagem e a parte oral, com brincadeiras."),
         ("Acompanhamento", "A fonoaudióloga explica os próximos passos e passa orientações para a família praticar em casa."),
     ],
     "faq": [
         ("Com que idade devo procurar a fono?", "Não precisa esperar uma idade certa. Se algo na fala, na compreensão ou na alimentação preocupa, vale marcar a avaliação."),
         ("A família participa do atendimento?", "Sim. A família recebe orientações para estimular a criança no dia a dia, entre uma sessão e outra."),
     ],
     "equipe": [AMANDA],
     },
    {"slug": "terapia-ocupacional-infantil-joao-pessoa", "foto": ("fotos/sala-parede-escalada.webp", "Sala de terapia ocupacional com parede de escalada e mesa infantil"), "cor": "amarelo", "nome": "Terapia ocupacional", "servico_msg": "terapia ocupacional",
     "h1": "Terapia ocupacional infantil em João Pessoa",
     "sub": "Ajuda a criança a ganhar autonomia no dia a dia (vestir-se, comer sozinha, segurar o lápis, brincar) e a lidar com sensibilidades a barulho, texturas e outros estímulos.",
     "description": "Terapia ocupacional infantil em João Pessoa. Agende na Clínica Guadalupe, Jardim Oceania, pelo WhatsApp.",
     # --- LP completa (rascunho; revisar com a profissional da área) ---
     "sinais": [
         "Dificuldade para se vestir, comer sozinha ou cuidar da higiene para a idade",
         "Segura o lápis com dificuldade, cansa ao desenhar ou evita recortar e pintar",
         "Incômodo forte com barulho, roupas, etiquetas, texturas de comida ou ao cortar cabelo e unhas",
         "Procura muito movimento, não para quieta ou se machuca sem perceber",
         "Parece desajeitada, tropeça muito ou tem dificuldade em brincadeiras de pegar e montar",
         "Dificuldade com rotinas, mudanças ou em manter a atenção nas tarefas",
     ],
     "como": [
         ("Chame no WhatsApp", "Conte o que você percebe no dia a dia da criança. A equipe tira suas dúvidas e marca o melhor horário."),
         ("Avaliação", "A terapeuta ocupacional conversa com a família sobre a rotina da criança. Depois observa como ela brinca, se movimenta e reage aos estímulos."),
         ("Acompanhamento", "A terapeuta explica os próximos passos e passa orientações para a família aplicar em casa e na escola."),
     ],
     "faq": [
         ("O que é integração sensorial?", "É uma abordagem da terapia ocupacional para a criança que reage demais ou de menos a sons, toques e movimentos. Na clínica, o atendimento usa salas com balanços, rede e escada suspensos."),
         ("A família participa do atendimento?", "Sim. A família recebe orientações para adaptar a rotina e estimular a autonomia da criança no dia a dia."),
     ],
     # Quem atende. nome/registro = None até a clínica informar (sem nome, a seção não aparece).
     "equipe": [{"cargo": "Terapeuta ocupacional", "nome": None, "registro": None}],
     },
    {"slug": "fisioterapia-infantil", "foto": ("fotos/servico-terapia-ocupacional.webp", "Profissional e criança junto à parede de escalada"), "cor": "azul", "ativo": False,  # sem profissional no momento (07/12/2026)
     "nome": "Fisioterapia infantil", "servico_msg": "fisioterapia",
     "h1": "Fisioterapia infantil em João Pessoa",
     "sub": "Acompanha o desenvolvimento motor: atraso para sentar, engatinhar ou andar, quedas frequentes, pouco equilíbrio, má postura ou andar na ponta dos pés.",
     "description": "Fisioterapia infantil em João Pessoa. Agende na Clínica Guadalupe, Jardim Oceania, pelo WhatsApp.",
     # --- LP completa (rascunho; revisar com a profissional da área) ---
     "sinais": [
         "Demora para firmar a cabeça, rolar, sentar, engatinhar ou andar",
         "Cai muito, tropeça com frequência ou tem pouco equilíbrio",
         "Anda na ponta dos pés ou com os pés muito virados para dentro ou para fora",
         "Corpo muito \"molinho\" ou muito rígido para a idade",
         "Postura torta, ombros caídos ou cabeça sempre virada para o mesmo lado",
         "Dificuldade para correr, pular ou subir escadas como as outras crianças",
     ],
     "como": [
         ("Chame no WhatsApp", "Conte o que você percebe nos movimentos da criança. A equipe tira suas dúvidas e marca o melhor horário."),
         ("Avaliação", "A fisioterapeuta conversa com a família sobre a história da criança. Depois observa como ela se movimenta, brinca, senta e anda."),
         ("Acompanhamento", "A fisioterapeuta explica os próximos passos e passa orientações de posicionamento e estímulos para a família fazer em casa."),
     ],
     "faq": [
         ("Bebê pode fazer fisioterapia?", "Sim. A fisioterapia acompanha desde bebês até crianças maiores. Se algo no desenvolvimento motor preocupa, não precisa esperar para marcar a avaliação."),
         ("A família participa do atendimento?", "Sim. A família recebe orientações para estimular os movimentos da criança no dia a dia, entre uma sessão e outra."),
     ],
     # Quem atende. nome/registro = None até a clínica informar (sem nome, a seção não aparece).
     "equipe": [{"cargo": "Fisioterapeuta", "nome": None, "registro": None}],
     },
    {"slug": "psicopedagogia-joao-pessoa", "foto": ("fotos/servico-psicopedagogia.webp", "Profissional acompanhando uma criança em atividade de escrita"), "cor": "lilas", "nome": "Psicopedagogia", "servico_msg": "psicopedagogia",
     "h1": "Psicopedagogia em João Pessoa",
     "sub": "Para a criança com dificuldade na leitura, na escrita ou na matemática, ou com pouca atenção nos estudos. Identifica onde está a dificuldade e monta estratégias com a família e a escola.",
     "description": "Psicopedagogia em João Pessoa. Agende na Clínica Guadalupe, Jardim Oceania, pelo WhatsApp.",
     # --- LP completa (rascunho; revisar com a profissional da área) ---
     "sinais": [
         "Dificuldade para aprender a ler e escrever no ritmo da turma",
         "Troca, omite ou inverte letras com frequência ao escrever",
         "Lê, mas não consegue contar o que entendeu",
         "Dificuldade com números, contas ou problemas de matemática",
         "Perde a atenção nas tarefas, esquece o que estudou ou não termina as atividades",
         "Evita estudar, chora na hora da lição ou diz que não é capaz",
     ],
     "como": [
         ("Chame no WhatsApp", "Conte o que você percebe nos estudos da criança. A equipe tira suas dúvidas e marca o melhor horário."),
         ("Avaliação", "A psicopedagoga conversa com a família sobre a história escolar. Depois observa como a criança lê, escreve, calcula e resolve desafios, com jogos e atividades."),
         ("Acompanhamento", "A psicopedagoga explica os próximos passos e monta estratégias de estudo com a família e a escola."),
     ],
     "faq": [
         ("Psicopedagogia é reforço escolar?", "Não. O reforço revisa a matéria da escola. A psicopedagogia busca entender como a criança aprende e o que está dificultando, para trabalhar a partir daí."),
         ("O que levar na primeira consulta?", "Se tiver, leve cadernos, provas, boletins e relatórios da escola. Eles ajudam a entender a dificuldade."),
     ],
     "equipe": [RENATA],
     },
    {"slug": "nutricao-infantil", "foto": ("fotos/servico-nutricao.webp", "Sala de atendimento infantil com mesa, cadeiras e brinquedos"), "cor": "verde", "ativo": False,  # sem profissional no momento (29/12/2026)
     "nome": "Nutrição infantil", "servico_msg": "nutrição",
     "h1": "Nutrição infantil em João Pessoa",
     "sub": "Cuida da alimentação da criança: seletividade alimentar, peso, alergias e intolerâncias, introdução alimentar do bebê e refeições mais tranquilas em casa.",
     "description": "Nutrição infantil em João Pessoa. Agende na Clínica Guadalupe, Jardim Oceania, pelo WhatsApp.",
     # --- LP completa (rascunho; revisar com profissional da área) ---
     "sinais": [
         "Come poucos alimentos e recusa quase tudo que é novo",
         "Rejeita alimentos pela textura, cor ou cheiro",
         "As refeições viraram briga, choro ou só acontecem com tela",
         "Ganho de peso abaixo ou acima do esperado para a idade",
         "Alergia ou intolerância alimentar que exige mudar o cardápio",
         "Dúvidas na introdução alimentar do bebê",
     ],
     "como": [
         ("Chame no WhatsApp", "Conte como está a alimentação da criança. A equipe tira suas dúvidas e marca o melhor horário."),
         ("Avaliação", "A conversa com a família passa pela rotina, pelas refeições e pela história de saúde. Depois vem a avaliação do crescimento e da alimentação."),
         ("Acompanhamento", "A família recebe um plano possível para a rotina da casa, com ajustes ao longo das consultas."),
     ],
     "faq": [
         ("Meu filho só come as mesmas coisas. É frescura?", "Nem sempre. A recusa pode ter relação com textura, cheiro, rotina ou alguma dificuldade para mastigar. A avaliação ajuda a entender o motivo."),
         ("A criança vai ter que fazer dieta?", "O foco é ajustar a alimentação da criança e da casa aos poucos, conforme a idade e a necessidade dela."),
     ],
     # Quem atende: a clínica ainda não informou o nome (sem nome, a seção não aparece).
     "equipe": [{"cargo": "Nutrição", "nome": None, "registro": None}],
     },
    {"slug": "consulta-medica-joao-pessoa", "foto": ("fotos/consultorio.webp", "Consultório da Clínica Guadalupe com mesa, cadeiras e estante"), "cor": "azul", "nome": "Consulta médica", "servico_msg": "consulta médica",
     "h1": "Consulta médica em João Pessoa",
     "sub": "Clínico geral e psiquiatra com hora marcada, no Jardim Oceania. Os dois atendem crianças e adultos.",
     "description": "Consulta com clínico geral e psiquiatra em João Pessoa. Agende na Clínica Guadalupe, Jardim Oceania, pelo WhatsApp.",
     "acao": "Agendar consulta", "titulo_form": "Agende a consulta",
     "nota_sinais": "Situações em que vale marcar uma consulta:",
     "selos": ["Atendimento particular", "Sem encaminhamento médico", "Estacionamento acessível", "Com hora marcada"],
     # --- LP completa (rascunho; revisar com os médicos) ---
     "sinais": [
         "Clínico geral: check-up, exames de rotina e acompanhamento da saúde",
         "Clínico geral: sintomas que persistem ou que você não sabe a quem levar",
         "Clínico geral: acompanhamento de pressão alta, diabetes e outras condições crônicas",
         "Psiquiatra: ansiedade, tristeza ou irritação que atrapalham a rotina",
         "Psiquiatra: dificuldade para dormir, se concentrar ou dar conta do dia a dia",
         "Psiquiatra: avaliação ou acompanhamento de tratamento com medicação",
     ],
     "como": [
         ("Chame no WhatsApp", "Diga se procura o clínico geral ou o psiquiatra. A equipe informa os horários disponíveis."),
         ("Consulta", "O médico ouve a sua história, examina e pede exames quando necessário."),
         ("Próximos passos", "O médico explica a conduta e combina o retorno. Se for o caso, orienta sobre outras áreas da clínica."),
     ],
     "faq": [
         ("Clínico geral ou psiquiatra: qual escolher?", "Para sintomas físicos, check-up ou quando há dúvida, comece pelo clínico geral. Para questões de saúde mental, você pode marcar direto com o psiquiatra."),
         ("Atende emergência?", "Não. O atendimento é com hora marcada. Em caso de emergência, ligue 192 (SAMU) ou procure um pronto-socorro."),
         ("Atende qual idade?", "O clínico geral e o psiquiatra atendem crianças e adultos."),
     ],
     "equipe": [LUIZ, EMERSON],
     },
]
SERVICOS = [s for s in TODOS_SERVICOS if s.get("ativo", True)]

# Selos da abertura das LPs completas.
SELOS = ["Atendimento particular", "Sem encaminhamento médico", "Estacionamento acessível", "Todas as idades"]

# "Por que a Guadalupe" (igual em todas as LPs completas).
DIFERENCIAIS = [
    ("Várias áreas em um só lugar", "Psicologia, fonoaudiologia, terapia ocupacional, psicopedagogia e outras áreas. Quando a criança precisa de mais de uma, os profissionais conversam entre si."),
    ("Espaço pensado para crianças", "Salas com balanços, rede, parede de escalada e materiais para o atendimento com brincadeiras."),
    ("A família junto no cuidado", "Escuta e orientação aos pais e responsáveis em todas as etapas."),
]

# Perguntas frequentes comuns a todas as LPs completas (vão depois das do serviço).
FAQ_GERAL = [
    ("Atende qual idade?", "Todas as idades, com foco no atendimento de crianças."),
    ("Preciso de encaminhamento médico?", "Não. Você pode agendar direto pelo WhatsApp."),
    ("Atende plano de saúde?", "Não. O atendimento é somente particular."),
    ("Tem estacionamento?", "Sim, estacionamento na frente da clínica, com acesso para pessoas com deficiência ou mobilidade reduzida."),
]

# Avaliações reais do Google (copiar do perfil). Lista vazia = seção não aparece.
# Formato: ("Nome como aparece no Google", "Texto da avaliação", 5)
AVALIACOES = []
GOOGLE_PERFIL = ""   # link do perfil no Google Maps (botão "Ver todas no Google")

# Mensagem dos botões da página principal (visita orgânica) (o site acrescenta o código de atendimento no fim).
MSG_HOME = ("Olá! Tudo bem? 😊\n"
            "Estou entrando em contato com a Clínica Guadalupe pelo site e gostaria de conhecer melhor "
            "os serviços oferecidos e receber mais informações sobre os atendimentos e agendamentos.")

# Endereços antigos que devem redirecionar (mantendo o gclid). "" = página principal.
# Slugs antigos (antes de 2026-12-29) → novo padrão "<serviço>-joao-pessoa" (como a Eko Dental).
REDIRECIONAMENTOS = {
    "praticas-integrativas": "",  # a clínica não oferece
    "avaliacao-desenvolvimento-infantil": "avaliacao-desenvolvimento-infantil-joao-pessoa/",
    "psicologia-infantil": "psicologia-infantil-joao-pessoa/",
    "fonoaudiologia": "fonoaudiologia-infantil-joao-pessoa/",
    "terapia-ocupacional": "terapia-ocupacional-infantil-joao-pessoa/",
    "psicopedagogia": "psicopedagogia-joao-pessoa/",
    "consulta-medica": "consulta-medica-joao-pessoa/",
    **{s["slug"]: "" for s in TODOS_SERVICOS if not s.get("ativo", True)},
}

# Página /links/ (link da bio do Instagram). Fica fora do sitemap e com noindex.
LINKS = {
    "chamada": "Desenvolvimento infantil em João Pessoa",
    "extra": "Estacionamento acessível",
    # Trocar pelo link exato do Perfil da Empresa no Google quando tiver (o mesmo de GOOGLE_PERFIL).
    "avaliacoes_url": "https://www.google.com/maps/search/?api=1&query=Cl%C3%ADnica+Guadalupe+Jardim+Oceania+Jo%C3%A3o+Pessoa",
    # Recesso: o aviso some sozinho depois de "recesso_ate" (AAAA-MM-DD). Deixe "" para não mostrar.
    # Exemplo: "recesso_texto": "Recesso de fim de ano: fechada de 24/12/2026 a 1º/01/2027.",
    #          "recesso_dias": ["2026-12-24", "2026-12-25", "2026-12-31", "2027-01-01"], "recesso_ate": "2027-01-01",
    "recesso_texto": "",
    "recesso_dias": [],
    "recesso_ate": "",
}

# Mensagem do botão principal (o site acrescenta o código de atendimento no fim).
MSG_INSTAGRAM = "Olá! Vim pelo Instagram da Clínica Guadalupe e gostaria de agendar uma avaliação."

# Cartões de serviço da /links/. "pedido" completa a frase "...gostaria de agendar <pedido>."
# "icone" = desenho em gerar_site.py; "cor" = cor do quadradinho (cores do logo).
SERVICOS_LINKS = [
    {"nome": "Autismo e TDAH", "sub": "Avaliação multiprofissional", "icone": "pecas", "cor": "azul",
     "pedido": "uma avaliação de autismo (TEA) ou TDAH"},
    {"nome": "Terapia ABA", "sub": "Intervenção no autismo (TEA)", "icone": "pecas", "cor": "azul",
     "pedido": "informações sobre a terapia ABA"},
    {"nome": "Modelo Denver", "sub": "Intervenção precoce (ESDM)", "icone": "coracao", "cor": "rosa",
     "pedido": "informações sobre o Modelo Denver"},
    {"nome": "Psicologia infantil", "sub": "Emoções e comportamento", "icone": "coracao", "cor": "rosa",
     "pedido": "uma avaliação de psicologia infantil"},
    {"nome": "Fonoaudiologia", "sub": "Fala e linguagem", "icone": "fala", "cor": "verde",
     "pedido": "uma avaliação de fonoaudiologia"},
    {"nome": "Terapia ocupacional", "sub": "Autonomia e integração sensorial", "icone": "mao", "cor": "amarelo",
     "pedido": "uma avaliação de terapia ocupacional"},
    {"nome": "Psicopedagogia", "sub": "Leitura, escrita e escola", "icone": "livro", "cor": "lilas",
     "pedido": "uma avaliação de psicopedagogia"},
    # Nutrição infantil pausada em 29/12/2026 (sem profissional). Para voltar, descomente.
    # {"nome": "Nutrição infantil", "sub": "Seletividade e alimentação", "icone": "maca", "cor": "verde",
    #  "pedido": "uma avaliação de nutrição infantil"},
    {"nome": "Psiquiatria", "sub": "Criança e adulto · Dr. Emerson", "icone": "mente", "cor": "lilas",
     "pedido": "uma consulta com o psiquiatra"},
    {"nome": "Clínico geral", "sub": "Saúde da família · Dr. Luiz Felipe", "icone": "esteto", "cor": "azul",
     "pedido": "uma consulta com o clínico geral"},
]
