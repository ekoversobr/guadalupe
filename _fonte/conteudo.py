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
    "rt_nome": "Ingrid Roberta Medeiros Costa Ourem",
    "rt_cargo": "Psicóloga",            # Ex.: "Psicóloga"
    "rt_registro": "CRP 13/7542",         # Ex.: "CRP-13/00000"
    "horario_curto": "Seg a sex, 8h às 19h",
    # Horários para o Google (schema.org). Ex.:
    # [{"dias": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "abre": "08:00", "fecha": "19:00"}]
    "horarios": [{"dias": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "abre": "08:00", "fecha": "19:00"}],
    "url_base": "https://www.clinicaguadalupejpa.com.br/",
    "gtm": "GTM-TLVG8JJH",                # Ex.: "GTM-XXXXXXX" (contêiner da Guadalupe)
    "logo": "logo-guadalupe.png",  # logo completo (LPs e compartilhamento)
    "icone": "icone-guadalupe.png",  # só os quadrados (topo e ícone da aba)
    "privacidade_data": "19 de junho de 2026",    # data da política, ex.: "10 de dezembro de 2026"
}

# Página principal (vitrine institucional).
HOME = {
    "titulo_seo": "Clínica de Desenvolvimento Infantil em João Pessoa | Clínica Guadalupe",
    "description": "Psicologia, fonoaudiologia, terapia ocupacional, fisioterapia e mais para crianças no Jardim Oceania, João Pessoa. Agende pelo WhatsApp.",
    "h1": "Clínica de Desenvolvimento Infantil em João Pessoa",
    "lead": "Psicologia, fonoaudiologia, terapia ocupacional, fisioterapia e outras áreas em um só lugar, no Jardim Oceania. Fale com a equipe pelo WhatsApp e agende a avaliação.",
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

# Fotos do espaço (em assets/fotos/). Sem fotos de pacientes: divulgação de imagem de
# criança só com autorização específica (Código de Cultura, regra 83).
FOTO_TOPO = ("fotos/sala-integracao-sensorial.webp", "Sala de atendimento com balanço, rede e escada suspensos")
FOTOS = [
    ("fotos/fachada.webp", "Fachada da Clínica Guadalupe", "Fachada"),
    ("fotos/recepcao.webp", "Recepção da Clínica Guadalupe", "Recepção"),
    ("fotos/sala-integracao-sensorial.webp", "Sala com balanço, rede e escada suspensos", "Sala com balanços e escada"),
    ("fotos/consultorio.webp", "Sala de atendimento com mesa e armários coloridos", "Sala de atendimento"),
    ("fotos/sala-atendimento.webp", "Sala com parede de escalada e mesa infantil", "Sala com parede de escalada"),
]

# Etapas do "Como funciona" da página principal.
ETAPAS = [
    ("Chame no WhatsApp", "Conte o que você busca para a criança. A equipe responde no horário de atendimento."),
    ("Marque a avaliação", "A equipe encontra o melhor horário para a família."),
    ("Avaliação com a equipe", "Na avaliação, o profissional explica as opções e os próximos passos para o caso."),
]

# Serviços: cada um vira uma página (rascunho de texto; quais viram LP de campanha: a definir) em /<slug>/ e pode ser usado como sitelink.
# Modelo (copie, preencha e tire o #):
# {"slug": "fonoaudiologia", "nome": "Fonoaudiologia", "servico_msg": "fonoaudiologia",
#  "h1": "Fonoaudiologia infantil em João Pessoa",
#  "sub": "Frase curta sobre o serviço, sem promessa de resultado.",
#  "description": "Fonoaudiologia infantil em João Pessoa. Agende a avaliação na Clínica Guadalupe pelo WhatsApp."},
SERVICOS = [
    {"slug": "psicologia-infantil", "nome": "Psicologia infantil", "servico_msg": "psicologia",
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
     # Quem atende. nome/registro = None até a clínica informar (o cartão mostra só o cargo).
     "equipe": [{"cargo": "Psicóloga infantil", "nome": None, "registro": None}],
     },
    {"slug": "fonoaudiologia", "nome": "Fonoaudiologia infantil", "servico_msg": "fonoaudiologia",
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
     # Quem atende. nome/registro = None até a clínica informar (o cartão mostra só o cargo).
     "equipe": [{"cargo": "Fonoaudióloga", "nome": None, "registro": None}],
     },
    {"slug": "terapia-ocupacional", "nome": "Terapia ocupacional", "servico_msg": "terapia ocupacional",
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
     # Quem atende. nome/registro = None até a clínica informar (o cartão mostra só o cargo).
     "equipe": [{"cargo": "Terapeuta ocupacional", "nome": None, "registro": None}],
     },
    {"slug": "fisioterapia-infantil", "nome": "Fisioterapia infantil", "servico_msg": "fisioterapia",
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
     # Quem atende. nome/registro = None até a clínica informar (o cartão mostra só o cargo).
     "equipe": [{"cargo": "Fisioterapeuta", "nome": None, "registro": None}],
     },
    {"slug": "psicopedagogia", "nome": "Psicopedagogia", "servico_msg": "psicopedagogia",
     "h1": "Psicopedagogia em João Pessoa",
     "sub": "Para a criança com dificuldade na leitura, na escrita ou na matemática, ou com pouca atenção nos estudos. Identifica onde está a dificuldade e monta estratégias com a família e a escola.",
     "description": "Psicopedagogia em João Pessoa. Agende na Clínica Guadalupe, Jardim Oceania, pelo WhatsApp."},
    {"slug": "nutricao-infantil", "nome": "Nutrição infantil", "servico_msg": "nutrição",
     "h1": "Nutrição infantil em João Pessoa",
     "sub": "Cuida da alimentação da criança: seletividade alimentar, peso, alergias e intolerâncias, introdução alimentar do bebê e refeições mais tranquilas em casa.",
     "description": "Nutrição infantil em João Pessoa. Agende na Clínica Guadalupe, Jardim Oceania, pelo WhatsApp."},
    {"slug": "consulta-medica", "nome": "Consulta médica", "servico_msg": "consulta médica",
     "h1": "Consulta médica na Clínica Guadalupe",
     "sub": "Atendimento médico com hora marcada. Pergunte pelo WhatsApp qual especialidade está disponível.",
     "description": "Consulta médica na Clínica Guadalupe. Agende na Clínica Guadalupe, Jardim Oceania, pelo WhatsApp."},
    {"slug": "praticas-integrativas", "nome": "Práticas integrativas", "servico_msg": "práticas integrativas",
     "h1": "Práticas integrativas em João Pessoa",
     "sub": "Abordagens complementares em saúde, usadas junto com o acompanhamento da criança e indicadas conforme a avaliação. Pergunte pelo WhatsApp quais práticas estão disponíveis.",
     "description": "Práticas integrativas em João Pessoa. Agende na Clínica Guadalupe, Jardim Oceania, pelo WhatsApp."},
]

# Selos da abertura das LPs completas.
SELOS = ["Convênio e particular", "Sem encaminhamento médico", "Estacionamento acessível", "Todas as idades"]

# "Por que a Guadalupe" (igual em todas as LPs completas).
DIFERENCIAIS = [
    ("Várias áreas em um só lugar", "Psicologia, fonoaudiologia, terapia ocupacional, fisioterapia e outras áreas. Quando a criança precisa de mais de uma, os profissionais conversam entre si."),
    ("Espaço pensado para crianças", "Salas com balanços, rede, parede de escalada e materiais para o atendimento com brincadeiras."),
    ("A família junto no cuidado", "Escuta e orientação aos pais e responsáveis em todas as etapas."),
]

# Perguntas frequentes comuns a todas as LPs completas (vão depois das do serviço).
FAQ_GERAL = [
    ("Atende qual idade?", "Todas as idades, com foco no atendimento de crianças."),
    ("Preciso de encaminhamento médico?", "Não. Você pode agendar direto pelo WhatsApp."),
    ("Atende convênio?", "Atendemos particular e convênios. Pergunte pelo WhatsApp se o seu plano é aceito."),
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
REDIRECIONAMENTOS = {}
