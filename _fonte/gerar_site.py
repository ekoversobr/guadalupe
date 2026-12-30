#!/usr/bin/env python3
"""Gera o site estático da Clínica Guadalupe a partir de _fonte/conteudo.py.

Páginas geradas:
  /               vitrine institucional
  /avaliacao/     landing page principal de leads (destino padrão das campanhas)
  /<servico>/     landing page de cada serviço (também usadas como sitelinks)
  /privacidade/   política de privacidade (LGPD)

Uso, na raiz do repositório:
    python3 _fonte/gerar_site.py
"""
import hashlib
import html
import json
import os
import sys
from urllib.parse import quote, urlparse

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "_fonte"))
from conteudo import (CLINICA as C, HOME, LP_PRINCIPAL as LP, ETAPAS, SERVICOS,  # noqa: E402
                      REDIRECIONAMENTOS, MSG_HOME, FOTO_TOPO, FOTOS,
                      EQUIPE, SELOS, DIFERENCIAIS, FAQ_GERAL, AVALIACOES, GOOGLE_PERFIL,
                      LINKS as L, MSG_INSTAGRAM, SERVICOS_LINKS,
                      FOTO_CONTATO, PARA_QUEM, DEPOIMENTOS)

E = html.escape


def conferir():
    """Para a geração e lista o que falta, em vez de publicar página com lacuna."""
    opcionais_clinica = {"meta_pixel"}  # campos que podem ficar vazios sem barrar a geração
    faltando = [f"CLINICA['{k}']" for k, v in C.items() if v in (None, "", []) and k not in opcionais_clinica]
    faltando += [f"HOME['{k}']" for k, v in HOME.items() if v in (None, "", [])]
    faltando += [f"LP_PRINCIPAL['{k}']" for k, v in LP.items() if v in (None, "", [])]
    if not SERVICOS:
        faltando.append("SERVICOS (nenhum serviço cadastrado)")
    for s in SERVICOS:
        for k in ("slug", "nome", "servico_msg", "h1", "sub", "description"):
            if not s.get(k):
                faltando.append(f"SERVICOS[{s.get('slug', '?')}]['{k}']")
    for arq in ([C.get("logo"), C.get("icone"), FOTO_TOPO[0], FOTO_CONTATO[0]] + [f[0] for f in FOTOS]
                + [s["foto"][0] for s in SERVICOS if s.get("foto")]):
        if arq and not os.path.exists(os.path.join(RAIZ, "assets", arq)):
            faltando.append(f"arquivo assets/{arq}")
    if faltando:
        print("Faltam dados em _fonte/conteudo.py:\n  - " + "\n  - ".join(faltando))
        sys.exit(1)


def _versao(arquivo):
    with open(os.path.join(RAIZ, "assets", arquivo), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


ICONE_PIN = ('<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20"><path fill="currentColor" '
             'd="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>')
ICONE_RELOGIO = ('<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20"><path fill="currentColor" '
                 'd="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 10.4 3.2 1.9-.8 1.3L11 13V7h2z"/></svg>')


def icone_wa(prefixo, tam=20):
    # Ícone oficial do WhatsApp (Brand Resource Center), versão branca.
    return (f'<img class="ico-wa" src="{prefixo}assets/whatsapp-glyph-white.svg" alt="" '
            f'width="{tam}" height="{tam}">')


def link_wa(mensagem):
    return f'https://wa.me/{C["whatsapp"]}?text=' + quote(mensagem)


def botao_wa(texto, classe="btn btn-wa", prefixo="", servico="pagina principal"):
    return (f'<a class="{classe}" href="{link_wa(MSG_HOME)}" target="_blank" rel="noopener" data-wa '
            f'data-servico="{E(servico)}">{icone_wa(prefixo, 22)}<span>{E(texto)}</span></a>')


def botao_flutuante(prefixo=""):
    return (f'<a class="wa-flutuante" href="{link_wa(MSG_HOME)}" target="_blank" rel="noopener" data-wa '
            f'data-servico="pagina principal" aria-label="Falar com a {E(C["nome"])} pelo WhatsApp">'
            f'{icone_wa(prefixo, 34)}</a>')


def rt_linha():
    return f'{C["rt_rotulo"]}: {C["rt_nome"]}, {C["rt_cargo"].lower()}, {C["rt_registro"]}'


def cabeca(titulo, descricao, caminho, prefixo, jsonld=None, classe_body="", noindex=False):
    canonical = C["url_base"] + caminho
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + "</script>\n"
    body = f' class="{classe_body}"' if classe_body else ""
    # Meta Pixel: só renderiza se C["meta_pixel"] estiver preenchido. Consentimento
    # revogado por padrão (LGPD); concedido pelo site.js ao aceitar o banner.
    mp = C.get("meta_pixel")
    pixel = ""
    if mp:
        pixel = f"""<!-- Meta Pixel (consentimento revogado por padrao; concedido ao aceitar o banner) -->
<script>
!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;
n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,
document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('consent','revoke');fbq('init','{mp}');
try{{if(localStorage.getItem('guadalupe_consent')==='granted'){{fbq('consent','grant');}}}}catch(e){{}}
fbq('track','PageView');
</script>
<noscript><img height="1" width="1" style="display:none" alt="" src="https://www.facebook.com/tr?id={mp}&ev=PageView&noscript=1"/></noscript>
<!-- End Meta Pixel -->
"""
    return f"""<!doctype html>
<html lang="pt-BR" data-marca="{E(C["nome"])}">
<head>
<!-- Consent Mode v2: padrão negado ANTES do GTM; restaura o aceite salvo (LGPD) -->
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',functionality_storage:'granted',security_storage:'granted',wait_for_update:500}});
try{{if(localStorage.getItem('guadalupe_consent')==='granted'){{gtag('consent','update',{{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}});dataLayer.push({{event:'consent_granted'}});}}}}catch(e){{}}
</script>
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','{C["gtm"]}');</script>
<!-- End Google Tag Manager -->
{pixel}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(titulo)}</title>
<meta name="description" content="{E(descricao)}">
<link rel="canonical" href="{canonical}">
{'<meta name="robots" content="noindex">' + chr(10) if noindex else ""}<meta name="theme-color" content="#2a78a8">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(titulo)}">
<meta property="og:description" content="{E(descricao)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{C["url_base"]}assets/{C["logo"]}">
<meta property="og:locale" content="pt_BR">
<link rel="icon" href="{prefixo}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{prefixo}assets/favicon-32.png">
<link rel="apple-touch-icon" href="{prefixo}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{prefixo}assets/site.css?v={V_CSS}">
{ld}<script src="{prefixo}assets/site.js?v={V_JS}" defer></script>
</head>
<body{body}>
<div class="faixa-cores" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></div>
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={C["gtm"]}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
<div id="consent-banner" class="consent-banner" hidden role="dialog" aria-label="Aviso de cookies">
  <p class="consent-text">Usamos cookies para medir resultados e melhorar sua experiência. Você escolhe. <a href="{prefixo}privacidade/">Política de privacidade</a></p>
  <div class="consent-actions">
    <button type="button" id="consent-accept" class="consent-accept">Aceitar</button>
    <button type="button" id="consent-reject" class="consent-reject">Recusar</button>
  </div>
</div>
"""


def topo(prefixo):
    return f"""<header class="topo">
  <div class="topo-in">
    <a class="marca" href="{prefixo or './'}" aria-label="{E(C["nome"])}, página inicial">
      <img src="{prefixo}assets/{C["icone"]}" alt="" width="44" height="44">
      <span><strong>{E(C["nome"])}</strong><small>{E(C["tipo"])}</small></span>
    </a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu-principal" aria-label="Abrir menu" hidden>
      <span></span><span></span><span></span>
    </button>
    <nav class="menu" id="menu-principal" aria-label="Menu">
      <a href="{prefixo}#servicos">Serviços</a>
      <a href="{prefixo}#equipe">Equipe</a>
      <a href="{prefixo}#espaco">Espaço</a>
      <a href="{prefixo}depoimentos/">Depoimentos</a>
      <a href="{prefixo}#onde-estamos">Onde estamos</a>
      {botao_wa("Agendar", "btn btn-wa btn-sm menu-cta", prefixo)}
    </nav>
  </div>
</header>
"""


def rodape(prefixo):
    return f"""<footer class="rodape">
  <div class="in">
    <p><strong>{E(C["nome"])}</strong> · {E(ENDERECO)} · CNPJ {E(C["cnpj"])}</p>
    <p>{E(rt_linha())}</p>
    <p>WhatsApp {E(C["telefone_exibicao"])} · {E(C["horario_curto"])}</p>
    <p><a href="{prefixo}privacidade/">Política de privacidade</a></p>
  </div>
</footer>
{botao_flutuante(prefixo)}
</body>
</html>
"""


def jsonld_clinica():
    return {
        "@context": "https://schema.org",
        "@type": "MedicalClinic",
        "name": C["nome"],
        "description": C["tipo"],
        "url": C["url_base"],
        "image": C["url_base"] + "assets/" + C["logo"],
        "telephone": "+" + C["whatsapp"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": C["rua"],
            "addressLocality": C["cidade"],
            "addressRegion": C["uf"],
            "postalCode": C["cep"],
            "addressCountry": "BR",
        },
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": h["dias"], "opens": h["abre"], "closes": h["fecha"]}
            for h in C["horarios"]
        ],
    }


def escrever(caminho_rel, conteudo):
    destino = os.path.join(RAIZ, caminho_rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(conteudo)


def cartao_equipe(m, p=""):
    """Cartão de um profissional. Sem nome informado, mostra só o cargo. Com "foto", mostra a foto no lugar do ícone."""
    cargo = m["cargo"]
    if m.get("nome") == C["rt_nome"]:
        cargo += " · " + C["rt_rotulo"]
    linhas = f'<p class="eq-cargo">{E(cargo)}</p>'
    if m.get("nome"):
        linhas = f'<p class="eq-nome">{E(m["nome"])}</p>' + linhas
    if m.get("registro"):
        linhas += f'<p class="eq-reg">{E(m["registro"])}</p>'
    foto = ICONE_PESSOA
    if m.get("foto"):
        foto = f'<img src="{p}assets/{m["foto"]}" alt="{E(m.get("nome", cargo))}" width="64" height="64" loading="lazy">'
    return f'      <div class="eq-card"><span class="eq-foto">{foto}</span><div>{linhas}</div></div>'


def pagina_inicial():
    cards = "\n".join(
        f"""      <a class="card-trat cor-{s.get('cor', 'azul')} revela" href="{s['slug']}/">
        {f'<img class="card-foto" src="assets/{s["foto"][0]}" alt="" width="400" height="300" loading="lazy">' if s.get("foto") else ""}
        <span class="card-corpo">
        <h3>{E(s['nome'])}</h3>
        <p>{E(s['sub'])}</p>
        <span class="mais">{E(s.get("acao", "Agendar avaliação"))} →</span>
        </span>
      </a>""" for s in SERVICOS)
    para_quem = "\n".join(
        f'      <div class="pq revela"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in PARA_QUEM)
    faq_home = "\n".join(f"      <details><summary>{E(q)}</summary><p>{E(r)}</p></details>" for q, r in FAQ_GERAL)
    sobre = "\n".join(f"      <p>{E(p)}</p>" for p in HOME["sobre"])
    fotos = "\n".join(
        f'      <li class="revela"><figure><img src="assets/{a}" alt="{E(alt)}" width="600" height="600" loading="lazy">'
        f'<figcaption>{E(leg)}</figcaption></figure></li>' for a, alt, leg in FOTOS)
    etapas = "\n".join(f"      <li><strong>{E(t)}</strong><span>{E(d)}</span></li>" for t, d in ETAPAS)
    equipe = "\n".join(cartao_equipe(m) for m in EQUIPE)
    corpo = f"""{topo("")}<main>
<section class="hero hero-fachada">
  <div class="in hero-grade">
   <div>
    <p class="selo">{E(C["tipo"])} · {E(C["cidade"])}</p>
    <h1>{E(HOME["h1"])}</h1>
    <p class="lead">{E(HOME["lead"])}</p>
    <p class="acoes">{botao_wa("Agendar avaliação pelo WhatsApp")}
      <a class="btn btn-claro" href="{LP["slug"]}/">Agendar avaliação</a></p>
    <ul class="fatos">
      <li>{ICONE_PIN}<span>{E(C["rua"])}, {E(C["bairro"])}</span></li>
      <li>{ICONE_RELOGIO}<span>{E(C["horario_curto"])}</span></li>
    </ul>
   </div>
   <div class="hero-foto"><img src="assets/{FOTO_TOPO[0]}" alt="{E(FOTO_TOPO[1])}" width="1200" height="900" fetchpriority="high"></div>
  </div>
</section>
<section class="secao" aria-labelledby="pq-titulo">
  <div class="in">
    <p class="sobretitulo">Para quem é</p>
    <h2 id="pq-titulo">Quando procurar a clínica</h2>
    <div class="grade-pq">
{para_quem}
    </div>
  </div>
</section>
<section class="secao destaque" id="servicos" aria-labelledby="serv-titulo">
  <div class="in">
    <p class="sobretitulo">Áreas de atendimento</p>
    <h2 id="serv-titulo">Serviços</h2>
    <div class="grade-cards">
{cards}
    </div>
  </div>
</section>
<section class="secao" id="equipe" aria-labelledby="equipe-titulo">
  <div class="in">
    <h2 id="equipe-titulo">Nossa equipe</h2>
    <div class="grade-eq">
{equipe}
    </div>
  </div>
</section>
<section class="secao" id="espaco" aria-labelledby="espaco-titulo">
  <div class="in">
    <h2 id="espaco-titulo">Nosso espaço</h2>
    <ul class="galeria">
{fotos}
    </ul>
  </div>
</section>
<section class="secao destaque" aria-labelledby="sobre-titulo">
  <div class="in estreito texto">
    <h2 id="sobre-titulo">Sobre a {E(C["nome"])}</h2>
{sobre}
  </div>
</section>
<section class="secao" aria-labelledby="como-titulo">
  <div class="in">
    <h2 id="como-titulo">Como agendar</h2>
    <ol class="etapas">
{etapas}
    </ol>
  </div>
</section>
<section class="secao destaque" aria-labelledby="faq-home-titulo">
  <div class="in estreito">
    <h2 id="faq-home-titulo">Perguntas frequentes</h2>
{faq_home}
  </div>
</section>
<section class="secao" id="agendar" aria-labelledby="form-home-titulo">
  <div class="in estreito">
    <h2 id="form-home-titulo">Agende pelo WhatsApp</h2>
    <p class="form-intro">Deixe seu nome e o que você procura. A conversa abre no WhatsApp com a mensagem pronta.</p>
    {formulario_wa("", None)}
  </div>
</section>
<section class="secao local" id="onde-estamos" aria-labelledby="onde-titulo">
  <div class="in grade-2">
    <div>
      <h2 id="onde-titulo">Onde estamos</h2>
      <p class="info">{ICONE_PIN}<span>{E(C["rua"])}<br>{E(C["bairro"])}, {E(C["cidade"])} - {E(C["uf"])}<br>CEP {E(C["cep"])}</span></p>
      <p class="info">{ICONE_RELOGIO}<span>{E(C["horario_curto"])}<br>Atendimento com horário agendado</span></p>
      <p class="acoes">{botao_wa("Agendar pelo WhatsApp")}
        <a class="btn btn-claro" href="{MAPA}" target="_blank" rel="noopener">Ver no mapa</a></p>
    </div>
    <div class="local-lado">
    <img class="foto-contato" src="assets/{FOTO_CONTATO[0]}" alt="{E(FOTO_CONTATO[1])}" width="1600" height="1200" loading="lazy">
    <div class="cartao-rt">
      <p class="rotulo">{E(C["rt_rotulo"])}</p>
      <p class="rt-nome">{E(C["rt_nome"])}</p>
      <p>{E(C["rt_cargo"])} · {E(C["rt_registro"])}</p>
    </div>
    </div>
  </div>
</section>
</main>
"""
    pagina = cabeca(HOME["titulo_seo"], HOME["description"], "", "", jsonld_clinica()) + corpo + rodape("")
    escrever("index.html", pagina)


ICONE_CHECK = ('<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20"><path fill="currentColor" '
               'd="M9.5 16.2 5.3 12l-1.4 1.4 5.6 5.6L20.1 8.4 18.7 7z"/></svg>')
ICONE_PESSOA = ('<svg aria-hidden="true" viewBox="0 0 24 24" width="34" height="34"><path fill="currentColor" '
                'd="M12 12a4.5 4.5 0 1 0 0-9 4.5 4.5 0 0 0 0 9zm0 2c-4.4 0-8 2.2-8 5v2h16v-2c0-2.8-3.6-5-8-5z"/></svg>')


def formulario_wa(p, selecionado):
    opcoes = "\n".join(
        f'          <option value="{E(s["servico_msg"])}"{" selected" if s["slug"] == selecionado else ""}>{E(s["nome"])}</option>'
        for s in SERVICOS)
    geral = "" if selecionado else " selected"
    return f"""<form id="form-agendar" class="form-wa" novalidate>
      <label for="nome">Seu nome</label>
      <input id="nome" name="nome" type="text" autocomplete="given-name" maxlength="60" placeholder="Como podemos chamar você?" required>
      <label for="telefone">Telefone <span class="label-opc">(opcional)</span></label>
      <input id="telefone" name="telefone" type="tel" autocomplete="tel" inputmode="tel" maxlength="20" placeholder="(83) 90000-0000">
      <label for="procedimento">Serviço</label>
      <select id="procedimento" name="procedimento">
{opcoes}
          <option value="uma avaliação"{geral}>Ainda não sei / avaliação geral</option>
      </select>
      <p class="fora-horario" data-fora-horario hidden>Estamos fora do horário agora. Envie sua mensagem: a equipe responde a partir das 8h do próximo dia útil.</p>
      <button type="submit" class="btn btn-wa btn-largo">{icone_wa(p, 24)}<span>Agendar pelo WhatsApp</span></button>
      <p id="form-aviso" class="lp-aviso" role="status" aria-live="polite"></p>
    </form>
    <a id="wa-envio" class="oculto" href="https://wa.me/{C["whatsapp"]}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true">WhatsApp</a>"""


def _galeria_servico(s):
    """Três fotos do espaço, diferentes de um serviço para outro."""
    i = [x["slug"] for x in SERVICOS].index(s["slug"]) if s in SERVICOS else 0
    outras = [f for f in FOTOS if not s.get("foto") or f[0] != s["foto"][0]]
    return [outras[(i * 2 + k) % len(outras)] for k in range(3)]


def _fundo_hero(s, p):
    foto = (s.get("foto") or ("fotos/fachada.webp",))[0]
    return f' style="--foto-hero: url(\'{p}assets/{foto}\')"'


def _foto_hero(s, p):
    if not s.get("foto"):
        return ""
    a, alt = s["foto"]
    return (f'<figure class="lp-hero-foto"><img src="{p}assets/{a}" alt="{E(alt)}" width="900" height="1200" '
            f'fetchpriority="high"></figure>')


def pagina_lp_completa(s):
    """LP longa: abertura com fachada ao fundo, sinais, como funciona, diferenciais,
    espaço, equipe, avaliações, perguntas, local e formulário no fim."""
    p = "../"
    servico = s["servico_msg"]
    selos = "".join(f"<li>{ICONE_CHECK}<span>{E(x)}</span></li>" for x in s.get("selos", SELOS))
    sinais = "\n".join(f"      <li class=\"revela\">{ICONE_CHECK}<span>{E(x)}</span></li>" for x in s["sinais"])
    como = "\n".join(f"      <li><strong>{E(t)}</strong><span>{E(d)}</span></li>" for t, d in s["como"])
    difs = "\n".join(f'      <div class="dif revela"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in DIFERENCIAIS)
    fotos = "\n".join(
        f'      <li><figure><img src="{p}assets/{a}" alt="{E(alt)}" width="510" height="510" loading="lazy">'
        f'<figcaption>{E(leg)}</figcaption></figure></li>' for a, alt, leg in _galeria_servico(s))
    proprias = list(s.get("faq", []))  # pergunta repetida no serviço substitui a geral
    perguntas = proprias + [f for f in FAQ_GERAL if f[0] not in [q for q, _ in proprias]]
    acao = s.get("acao", "Agendar avaliação")
    faq = "\n".join(f"      <details><summary>{E(q)}</summary><p>{E(r)}</p></details>" for q, r in perguntas)

    equipe = ""
    if any(m.get("nome") for m in s.get("equipe", [])):  # sem nome informado, a seção não aparece
        membros = list(s["equipe"])
        if C["rt_nome"] not in [m.get("nome") for m in membros]:
            membros.append({"nome": C["rt_nome"], "cargo": C["rt_cargo"], "registro": C["rt_registro"]})
        cards = [cartao_equipe(m, p) for m in membros]
        equipe = f"""<section class="secao" aria-labelledby="eq-titulo">
  <div class="in">
    <h2 id="eq-titulo">Quem atende</h2>
    <div class="grade-eq">
{chr(10).join(cards)}
    </div>
  </div>
</section>
"""

    avals = ""
    if AVALIACOES:
        itens = "\n".join(
            f'      <figure class="aval"><p class="estrelas" aria-label="{n} de 5 estrelas">{"★" * n}</p>'
            f'<blockquote>{E(t)}</blockquote><figcaption>{E(nome)} · Google</figcaption></figure>'
            for nome, t, n in AVALIACOES)
        link = (f'<p class="centro"><a class="btn btn-claro" href="{E(GOOGLE_PERFIL)}" target="_blank" rel="noopener">'
                f'Ver todas no Google</a></p>') if GOOGLE_PERFIL else ""
        avals = f"""<section class="secao destaque" aria-labelledby="av-titulo">
  <div class="in">
    <h2 id="av-titulo">O que as famílias dizem</h2>
    <div class="grade-av">
{itens}
    </div>
    {link}
  </div>
</section>
"""

    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in perguntas]}

    corpo = f"""<header class="topo topo-lp">
  <div class="topo-in">
    <a class="marca" href="{p}" aria-label="{E(C["nome"])}, página inicial">
      <img src="{p}assets/{C["icone"]}" alt="" width="40" height="40">
      <span><strong>{E(C["nome"])}</strong><small>{E(C["tipo"])}</small></span>
    </a>
    {botao_wa("WhatsApp", "btn btn-wa btn-sm", p, servico)}
  </div>
</header>
<main>
<section class="lp-hero cor-{s.get("cor", "azul")}"{_fundo_hero(s, p)}>
  <div class="in lp-hero-grade">
   <div>
    <p class="lp-local">{ICONE_PIN}<span>{E(C["bairro_curto"])}, {E(C["cidade"])} · {E(C["horario_curto"])}</span></p>
    <h1>{E(s["h1"])}</h1>
    <p class="lp-lead">{E(s["sub"])}</p>
    <a class="btn btn-wa btn-hero" href="#agendar">{icone_wa(p, 22)}<span>{E(acao)}</span></a>
    <ul class="selos">{selos}</ul>
   </div>
   {_foto_hero(s, p)}
  </div>
</section>
<section class="secao destaque" aria-labelledby="sinais-titulo">
  <div class="in">
    <h2 id="sinais-titulo">Quando procurar</h2>
    <p class="nota">{E(s.get("nota_sinais", "Alguns sinais de que vale conversar com um profissional:"))}</p>
    <ul class="sinais">
{sinais}
    </ul>
    <p><a class="btn btn-wa" href="#agendar">{icone_wa(p, 22)}<span>Quero agendar</span></a></p>
  </div>
</section>
<section class="secao" aria-labelledby="como-titulo">
  <div class="in">
    <h2 id="como-titulo">Como funciona</h2>
    <ol class="etapas">
{como}
    </ol>
  </div>
</section>
<section class="secao destaque" aria-labelledby="dif-titulo">
  <div class="in">
    <h2 id="dif-titulo">Por que a {E(C["nome"])}</h2>
    <div class="grade-dif">
{difs}
    </div>
  </div>
</section>
<section class="secao" aria-labelledby="espaco-titulo">
  <div class="in">
    <h2 id="espaco-titulo">Nosso espaço</h2>
    <ul class="galeria galeria-3">
{fotos}
    </ul>
  </div>
</section>
{equipe}{avals}<section class="secao{"" if avals else " destaque"}" aria-labelledby="faq-titulo">
  <div class="in estreito">
    <h2 id="faq-titulo">Perguntas frequentes</h2>
{faq}
  </div>
</section>
<section class="secao" aria-labelledby="onde-titulo">
  <div class="in">
    <h2 id="onde-titulo">Onde estamos</h2>
    <p class="info">{ICONE_PIN}<span>{E(C["rua"])}<br>{E(C["bairro"])}, {E(C["cidade"])} - {E(C["uf"])} · CEP {E(C["cep"])}<br>Estacionamento acessível na frente da clínica</span></p>
    <p class="info">{ICONE_RELOGIO}<span>{E(C["horario_curto"])} · com horário agendado</span></p>
    <p><a class="btn btn-claro" href="{MAPA}" target="_blank" rel="noopener">Ver no mapa</a></p>
  </div>
</section>
<section class="lp-final" id="agendar" aria-labelledby="ag-titulo">
  <div class="lp-card">
    <h2 id="ag-titulo">{E(s.get("titulo_form", "Agende a avaliação"))}</h2>
    <p class="lp-sub">Informe seu nome e o WhatsApp abre com a mensagem pronta para enviar.</p>
    {formulario_wa(p, s["slug"])}
    <p class="lp-nota">{E(C["horario_curto"])}</p>
  </div>
</section>
</main>
"""
    ld = jsonld_clinica()
    cab = cabeca(f'{s["h1"]} | {C["nome"]}', s["description"], s["slug"] + "/", p, ld, "pagina-lpc")
    cab = cab.replace("<script src=", '<script type="application/ld+json">' + json.dumps(faq_ld, ensure_ascii=False) + "</script>\n<script src=", 1)
    escrever(f'{s["slug"]}/index.html', cab + corpo + rodape(p))


def pagina_lp(slug, h1, sub, description, selecionado=None):
    """Landing page enxuta: cartão com título, formulário curto e botão para o WhatsApp.

    O formulário pede só o nome de quem entra em contato e o serviço. Nada sobre
    a criança ou a saúde dela: isso fica para o atendimento.
    """
    p = "../"
    opcoes = "\n".join(
        f'          <option value="{E(s["servico_msg"])}"{" selected" if s["slug"] == selecionado else ""}>{E(s["nome"])}</option>'
        for s in SERVICOS)
    geral = "" if selecionado else " selected"
    corpo = f"""<main class="lp">
  <section class="lp-card" aria-labelledby="lp-titulo">
    <a class="lp-logo" href="{p}" aria-label="{E(C["nome"])}, página inicial">
      <img src="{p}assets/{C["logo"]}" alt="{E(C["nome"])}" width="150" height="141">
    </a>
    <h1 id="lp-titulo">{E(h1)}</h1>
    <p class="lp-sub">{E(sub)}</p>
    <form id="form-agendar" novalidate>
      <label for="nome">Seu nome</label>
      <input id="nome" name="nome" type="text" autocomplete="given-name" maxlength="60" placeholder="Como podemos chamar você?" required>
      <label for="telefone">Telefone <span class="label-opc">(opcional)</span></label>
      <input id="telefone" name="telefone" type="tel" autocomplete="tel" inputmode="tel" maxlength="20" placeholder="(83) 90000-0000">
      <label for="procedimento">Serviço</label>
      <select id="procedimento" name="procedimento">
{opcoes}
          <option value="uma avaliação"{geral}>Ainda não sei / avaliação geral</option>
      </select>
      <button type="submit" class="btn btn-wa btn-largo">{icone_wa(p, 24)}<span>Agendar pelo WhatsApp</span></button>
      <p id="form-aviso" class="lp-aviso" role="status" aria-live="polite"></p>
    </form>
    <a id="wa-envio" class="oculto" href="https://wa.me/{C["whatsapp"]}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true">WhatsApp</a>
    <p class="lp-nota">O WhatsApp abre com a sua mensagem pronta para enviar.<br>{E(C["horario_curto"])}</p>
    <p class="lp-rodape">{E(C["rua"])}, {E(C["bairro"])}, {E(C["cidade"])} - {E(C["uf"])}<br>
      {E(rt_linha())} · <a href="{p}privacidade/">Privacidade</a></p>
  </section>
</main>
{botao_flutuante(p)}
</body>
</html>
"""
    pagina = cabeca(f'{h1} | {C["nome"]}', description, slug + "/", p, jsonld_clinica(), "pagina-lp") + corpo
    escrever(f"{slug}/index.html", pagina)


# Ícones de linha (24x24, traço) usados na /links/.
_ICONES = {
    "pecas": '<path d="M4 4h6v2a2 2 0 1 0 4 0V4h6v6h-2a2 2 0 1 0 0 4h2v6h-6v-2a2 2 0 1 0-4 0v2H4v-6h2a2 2 0 1 0 0-4H4z"/>',
    "coracao": '<path d="M12 20s-7.5-4.4-7.5-10A4.3 4.3 0 0 1 12 7.4 4.3 4.3 0 0 1 19.5 10c0 5.6-7.5 10-7.5 10z"/>',
    "fala": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h.01M12 10h.01M16 10h.01"/>',
    "mao": '<path d="M8 12V5.5a1.5 1.5 0 0 1 3 0V11M11 10V4.5a1.5 1.5 0 0 1 3 0V11M14 10.5V6a1.5 1.5 0 0 1 3 0v7c0 4.5-2.5 7.5-6.5 7.5-2.5 0-4-1.2-5.3-3.2L3.6 14a1.5 1.5 0 0 1 2.6-1.5L8 15"/>',
    "livro": '<path d="M3 5.5C5.5 4.5 8.5 4.5 12 6.5c3.5-2 6.5-2 9-1V19c-2.5-1-5.5-1-9 1-3.5-2-6.5-2-9-1z"/><path d="M12 6.5V20"/>',
    "maca": '<path d="M12 7.5C10 6 5 6 5 11.5 5 16 8 20.5 10.5 20.5c.8 0 1-.4 1.5-.4s.7.4 1.5.4C16 20.5 19 16 19 11.5 19 6 14 6 12 7.5z"/><path d="M12 7.5c0-2 1-3.5 3-4"/>',
    "mente": '<path d="M9 21v-3.5H7a2 2 0 0 1-2-2V13l-1.5-.8L5 9.5C5 5.9 7.9 3 11.5 3S18 5.9 18 9.5c0 2.2-1 4-2.5 5.2V21"/><path d="M10 9.5a1.8 1.8 0 0 1 3.5.5c0 1.2-1.7 1.4-1.7 2.6"/>',
    "esteto": '<path d="M6 3v6a4 4 0 0 0 8 0V3"/><path d="M10 13v2a5 5 0 0 0 10 0v-2"/><circle cx="20" cy="11" r="2"/>',
    "estrela": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "site": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>',
    "rota": '<path d="M3 11l18-8-8 18-2-8z"/>',
    "tel": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    "seta": '<path d="m9 6 6 6-6 6"/>',
    "pin": '<path d="M12 21s-7-6.3-7-12a7 7 0 0 1 14 0c0 5.7-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    "relogio": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "carro": '<path d="M5 16V11l2-5h10l2 5v5M5 16h14M5 16v2M19 16v2M7.5 13h.01M16.5 13h.01"/>',
}


def ico(nome, tam=22):
    return (f'<svg aria-hidden="true" viewBox="0 0 24 24" width="{tam}" height="{tam}" fill="none" '
            f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            f'{_ICONES[nome]}</svg>')


def pagina_links():
    """Link da bio do Instagram: WhatsApp em destaque, serviços com mensagem pronta, avaliações e site."""
    p = "../"
    servicos = "\n".join(
        f"""      <a class="lk-serv" href="{link_wa(f'Olá! Vim pelo Instagram da {C["nome"]} e gostaria de agendar {s["pedido"]}.')}" target="_blank" rel="noopener" data-wa data-servico="links: {E(s['nome'].lower())}">
        <span class="lk-ico c-{s['cor']}">{ico(s['icone'])}</span>
        <strong>{E(s['nome'])}</strong>
        <small>{E(s['sub'])}</small>
        <span class="lk-seta">{ico('seta', 18)}</span>
      </a>""" for s in SERVICOS_LINKS)
    recesso = ""
    if L.get("recesso_texto"):
        recesso = f'  <p class="lk-recesso" data-ate="{L["recesso_ate"]}">{E(L["recesso_texto"])}</p>\n'
    perfil = GOOGLE_PERFIL or L["avaliacoes_url"]
    corpo = f"""<main class="lk">
  <header class="lk-topo">
    <img class="lk-logo" src="{p}assets/{C["logo"]}" alt="{E(C["nome"])}" width="96" height="90">
    <h1>{E(C["nome"])}</h1>
    <p class="lk-chamada">{E(L["chamada"])}</p>
    <p class="lk-end">{ico('pin', 16)}<span>{E(C["rua"])} · {E(C["bairro"])}</span></p>
    <ul class="lk-chips">
      <li id="lk-status" class="lk-status" data-recesso="{','.join(L.get('recesso_dias', []))}" hidden></li>
      <li>{ico('relogio', 15)}<span>Seg–Sex 8h–19h</span></li>
      <li>{ico('carro', 15)}<span>{E(L["extra"])}</span></li>
    </ul>
  </header>

  <section class="lk-principal" aria-label="Contato">
    <a class="lk-wa" href="{link_wa(MSG_INSTAGRAM)}" target="_blank" rel="noopener" data-wa data-servico="links: principal">
      <span class="lk-wa-ico">{icone_wa(p, 26)}</span>
      <span class="lk-wa-txt"><strong>Agendar pelo WhatsApp</strong><small>Recepção · {E(C["telefone_exibicao"])}</small></span>
      <span class="lk-seta">{ico('seta', 20)}</span>
    </a>
    <div class="lk-duo">
      <a class="lk-sec" href="{MAPA}" target="_blank" rel="noopener">{ico('rota', 18)}<span>Como chegar</span></a>
      <a class="lk-sec" href="tel:+{C["whatsapp"]}">{ico('tel', 18)}<span>Ligar agora</span></a>
    </div>
  </section>

  <section aria-labelledby="lk-serv-titulo">
    <h2 id="lk-serv-titulo" class="lk-rotulo">Escolha o atendimento</h2>
    <div class="lk-grade">
{servicos}
    </div>
  </section>

  <section aria-labelledby="lk-mais-titulo">
    <h2 id="lk-mais-titulo" class="lk-rotulo">Conheça mais</h2>
    <a class="lk-linha lk-ouro" href="{perfil}" target="_blank" rel="noopener">
      <span class="lk-ico c-amarelo">{ico('estrela')}</span>
      <span class="lk-linha-txt"><strong>Avaliações no Google</strong><small>Veja o que as famílias dizem da clínica</small></span>
      <span class="lk-seta">{ico('seta', 18)}</span>
    </a>
    <a class="lk-linha" href="{p}">
      <span class="lk-ico c-azul">{ico('site')}</span>
      <span class="lk-linha-txt"><strong>Ver site completo</strong><small>Serviços, equipe, fotos e localização</small></span>
      <span class="lk-seta">{ico('seta', 18)}</span>
    </a>
  </section>

{recesso}  <footer class="lk-rodape">
    <p>{E(C["razao_social"])} · CNPJ {E(C["cnpj"])}</p>
    <p>{E(rt_linha())} · <a href="{p}privacidade/">Privacidade</a></p>
  </footer>
</main>
</body>
</html>
"""
    pagina = cabeca(f'{C["nome"]} | Links',
                    "Agende na Clínica Guadalupe, desenvolvimento infantil no Jardim Oceania, João Pessoa: WhatsApp, como chegar, serviços e avaliações.",
                    "links/", p, jsonld_clinica(), "pagina-links", noindex=True) + corpo
    escrever("links/index.html", pagina)


def pagina_privacidade():
    p = "../"
    corpo = f"""{topo(p)}<main>
<section class="secao">
  <div class="in estreito texto">
    <h1>Política de privacidade</h1>
    <p>Última atualização: {E(ATUALIZACAO)}.</p>
    <p>Esta política explica como o site da {E(C["nome"])} ({E(ENDERECO)}, CNPJ {E(C["cnpj"])}) trata informações de quem o visita, conforme a Lei Geral de Proteção de Dados (Lei nº 13.709/2018).</p>
    <h2>O que coletamos neste site</h2>
    <p>Nas páginas de agendamento, o nome e o serviço que você informa servem apenas para montar a mensagem do WhatsApp. Eles não são gravados pelo site. O contato acontece pelo WhatsApp, quando você decide enviar a mensagem. Não informe no site dados de saúde nem dados da criança.</p>
    <p>Quando você chega ao site por um anúncio do Google, o endereço da página traz um identificador do clique, criado pelo Google. O site gera um código de atendimento (por exemplo, GD7F3K), guarda esse código no seu navegador e o inclui na mensagem do WhatsApp. O código e o identificador do clique são registrados em uma planilha de acesso restrito da clínica e da agência que gerencia os anúncios, sem nome, telefone ou outros dados pessoais.</p>
    <h2>Para que usamos</h2>
    <p>Para saber quais anúncios trazem famílias até a clínica e informar ao Google Ads quais cliques resultaram em agendamento. Isso permite investir melhor e mostrar menos anúncios irrelevantes.</p>
    <h2>Cookies e ferramentas de terceiros</h2>
    <p>O site usa o Google Tag Manager, o Google Analytics e as ferramentas de medição do Google Ads, que podem gravar cookies no seu navegador. Você pode apagar ou bloquear cookies nas configurações do navegador.</p>
    <h2>Mensagens pelo WhatsApp</h2>
    <p>As conversas pelo WhatsApp são usadas para atendimento e agendamento. Informações clínicas são tratadas no atendimento, com sigilo profissional.</p>
    <h2>Seus direitos</h2>
    <p>Você pode pedir acesso, correção ou exclusão dos seus dados pelo WhatsApp {E(C["telefone_exibicao"])}.</p>
    <h2>Responsável</h2>
    <p>{E(C["nome"])}, {E(ENDERECO)}. {E(rt_linha())}.</p>
  </div>
</section>
</main>
"""
    pagina = cabeca(f'Política de privacidade | {C["nome"]}',
                    f'Como o site da {C["nome"]} trata as informações de quem o visita.',
                    "privacidade/", p) + corpo + rodape(p)
    escrever("privacidade/index.html", pagina)


def pagina_depoimentos():
    """Página própria de depoimentos em vídeo (saiu da home em 2026-12-29).
    Famílias com autorização de imagem; legendas sem promessa de resultado (Código, cap. 12)."""
    p = "../"
    depoimentos = "\n".join(
        f'      <li class="depo revela"><div class="depo-moldura">'
        f'<iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{E(leg)}" loading="lazy" '
        f'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
        f'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'
        f'<p class="depo-leg">{E(leg)}</p></li>' for vid, leg in DEPOIMENTOS)
    corpo = f"""{topo(p)}<main>
<section class="secao" aria-labelledby="depo-titulo">
  <div class="in">
    <p class="sobretitulo">Histórias reais</p>
    <h1 id="depo-titulo">Famílias que confiam na Guadalupe</h1>
    <p class="form-intro">Vídeos de famílias atendidas na clínica, compartilhados com a autorização delas. Cada caso é único: estes relatos são experiências pessoais e não representam garantia de resultado.</p>
    <ul class="grade-depo">
{depoimentos}
    </ul>
    <p class="acoes centro">{botao_wa("Agendar avaliação pelo WhatsApp", "btn btn-wa", p, "depoimentos")}
      <a class="btn btn-claro" href="{p}">Voltar à página inicial</a></p>
  </div>
</section>
</main>
"""
    pagina = cabeca(f'Depoimentos de famílias | {C["nome"]}',
                    f'Vídeos de famílias atendidas na {C["nome"]}, clínica de desenvolvimento infantil no Jardim Oceania, João Pessoa. Compartilhados com autorização.',
                    "depoimentos/", p, jsonld_clinica()) + corpo + rodape(p)
    escrever("depoimentos/index.html", pagina)


def redirecionamentos():
    for antigo, novo in REDIRECIONAMENTOS.items():
        arquivo = antigo.endswith(".html")
        nivel = "../" * (antigo.count("/") + (0 if arquivo else 1))
        destino = (nivel + novo) or "./"
        escrever(antigo if arquivo else f"{antigo}/index.html", f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="robots" content="noindex">
<link rel="canonical" href="{C["url_base"]}{novo}">
<script>location.replace("{destino}" + location.search + location.hash);</script>
<meta http-equiv="refresh" content="0; url={destino}">
<title>{E(C["nome"])}</title></head>
<body><p><a href="{destino}">{E(C["nome"])}</a></p></body></html>
""")


def pagina_404():
    base = urlparse(C["url_base"]).path or "/"
    escrever("404.html", f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Página não encontrada | {E(C["nome"])}</title>
<link rel="stylesheet" href="{base}assets/site.css"></head>
<body><main class="secao"><div class="in estreito texto">
<h1>Página não encontrada</h1>
<p>Esse endereço não existe. <a href="{base}">Ir para a página inicial da {E(C["nome"])}</a>.</p>
</div></main>{botao_flutuante(base)}</body></html>
""")


def sitemap():
    urls = ([C["url_base"], C["url_base"] + LP["slug"] + "/"]
            + [C["url_base"] + s["slug"] + "/" for s in SERVICOS]
            + ([C["url_base"] + "depoimentos/"] if DEPOIMENTOS else [])
            + [C["url_base"] + "privacidade/"])
    corpo = "\n".join(f"  <url><loc>{u}</loc></url>" for u in urls)
    escrever("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{corpo}\n</urlset>\n')
    escrever("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {C['url_base']}sitemap.xml\n")


def montar_dist():
    """Copia o site pronto para dist/ (o que vai para o Cloudflare Pages), sem _fonte, .git e README."""
    import shutil
    dist = os.path.join(RAIZ, "dist")
    shutil.rmtree(dist, ignore_errors=True)
    os.makedirs(dist, exist_ok=True)
    fora = {"_fonte", ".git", "dist", "README.md", "CNAME", ".gitignore", "node_modules", ".wrangler", "wrangler.jsonc", "package.json", "package-lock.json"}
    for nome in os.listdir(RAIZ):
        if nome in fora or nome.startswith("."):
            continue
        origem = os.path.join(RAIZ, nome)
        if os.path.isdir(origem):
            shutil.copytree(origem, os.path.join(dist, nome), ignore=shutil.ignore_patterns("__pycache__"), dirs_exist_ok=True)
        else:
            shutil.copy2(origem, dist)
    with open(os.path.join(dist, "_headers"), "w", encoding="utf-8") as f:
        f.write("/assets/fotos/*\n  Cache-Control: public, max-age=2592000\n"
                "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")


if __name__ == "__main__":
    conferir()
    ATUALIZACAO = C["privacidade_data"]
    V_CSS = _versao("site.css")
    V_JS = _versao("site.js")
    ENDERECO = f'{C["rua"]}, {C["bairro"]}, {C["cidade"]} - {C["uf"]}, CEP {C["cep"]}'
    MAPA = "https://www.google.com/maps/search/?api=1&query=" + quote(ENDERECO)
    pagina_inicial()
    pagina_lp(LP["slug"], LP["h1"], LP["sub"], LP["description"])
    for s in SERVICOS:
        if s.get("sinais"):
            pagina_lp_completa(s)
        else:
            pagina_lp(s["slug"], s["h1"], s["sub"], s["description"], selecionado=s["slug"])
    pagina_privacidade()
    if DEPOIMENTOS:
        pagina_depoimentos()
    pagina_links()
    redirecionamentos()
    pagina_404()
    sitemap()
    montar_dist()
    print("Site gerado (publicar: npx wrangler deploy).")
