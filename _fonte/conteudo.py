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
    "whatsapp": None,            # só números, com 55 + DDD. Ex.: "5583999999999"
    "telefone_exibicao": None,   # Ex.: "(83) 99999-9999"
    "rua": "Rua Antônio Justino de Andrade, 169",
    "bairro": "Jardim Oceania",
    "bairro_curto": "Jardim Oceania",
    "cep": "58037-068",
    "rt_rotulo": None,           # "Responsável técnica" ou "Responsável técnico"
    "rt_nome": None,
    "rt_cargo": None,            # Ex.: "Psicóloga"
    "rt_registro": None,         # Ex.: "CRP-13/00000"
    "horario_curto": None,       # Ex.: "Seg a sex, 8h às 19h"
    # Horários para o Google (schema.org). Ex.:
    # [{"dias": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "abre": "08:00", "fecha": "19:00"}]
    "horarios": None,
    "url_base": "https://ekoversobr.github.io/guadalupe/",
    "gtm": None,                 # Ex.: "GTM-XXXXXXX" (contêiner da Guadalupe)
    "logo": None,                # arquivo em assets/, ex.: "logo-guadalupe.png"
    "privacidade_data": None,    # data da política, ex.: "10 de dezembro de 2026"
}

# Página principal (vitrine institucional).
HOME = {
    "titulo_seo": None,          # Ex.: "Clínica de Desenvolvimento Infantil em João Pessoa | Clínica Guadalupe"
    "description": None,         # até ~155 caracteres
    "h1": None,
    "lead": None,                # 1 ou 2 frases abaixo do título
    "sobre": None,               # lista de parágrafos sobre a clínica
}

# Landing page principal de leads (destino padrão das campanhas): /avaliacao/
LP_PRINCIPAL = {
    "slug": "avaliacao",
    "h1": None,                  # Ex.: "Agende a avaliação do seu filho"
    "sub": None,
    "description": None,
}

# Etapas do "Como funciona" da página principal.
ETAPAS = [
    ("Chame no WhatsApp", "Conte o que você busca para a criança. A equipe responde no horário de atendimento."),
    ("Marque a avaliação", "A equipe encontra o melhor horário para a família."),
    ("Avaliação com a equipe", "Na avaliação, o profissional explica as opções e os próximos passos para o caso."),
]

# Serviços: cada um vira uma landing page em /<slug>/ e pode ser usado como sitelink.
# Modelo (copie, preencha e tire o #):
# {"slug": "fonoaudiologia", "nome": "Fonoaudiologia", "servico_msg": "fonoaudiologia",
#  "h1": "Fonoaudiologia infantil em João Pessoa",
#  "sub": "Frase curta sobre o serviço, sem promessa de resultado.",
#  "description": "Fonoaudiologia infantil em João Pessoa. Agende a avaliação na Clínica Guadalupe pelo WhatsApp."},
SERVICOS = []

# Mensagem dos botões da página principal (o site acrescenta o código de atendimento no fim).
MSG_HOME = ("Olá, tudo bem? Cliquei no anúncio da Clínica Guadalupe no Google, fui ao site e cliquei "
            "no botão do WhatsApp e gostaria de mais informações.")

# Endereços antigos que devem redirecionar (mantendo o gclid). "" = página principal.
REDIRECIONAMENTOS = {}
