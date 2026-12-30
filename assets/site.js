/*
 * Clínica Guadalupe: código de atendimento nos links do WhatsApp.
 *
 * 1. Quando o visitante chega por um anúncio do Google, o endereço traz o
 *    parâmetro gclid. O site gera um código curto (ex.: GD7F3K) e guarda os
 *    dois no navegador por 90 dias.
 * 2. Se ENDPOINT estiver preenchido, o par código + gclid é enviado uma vez
 *    para a planilha (aba "Cliques do site"). Nenhum dado pessoal é enviado.
 * 3. Todos os links com data-wa recebem o código no fim da mensagem.
 * 4. No clique, envia o evento "whatsapp_click" para o dataLayer (GTM).
 */
(function () {
  "use strict";

  var ENDPOINT = "https://script.google.com/macros/s/AKfycbztYeJLI_IFy6JOBVhjhv_IIgWXCLas-7cagTQM1782GudWYtZyWnj8DMdf9TyF0QkeOg/exec"; // Apps Script da planilha de leads da Guadalupe
  var CHAVE = "guadalupe_atendimento";
  var VALIDADE_MS = 90 * 24 * 60 * 60 * 1000;

  function gerarCodigo() {
    var letras = "ABCDEFGHJKMNPQRSTUVWXYZ23456789";
    var c = "GD";
    for (var i = 0; i < 4; i++) c += letras.charAt(Math.floor(Math.random() * letras.length));
    return c;
  }

  function ler() {
    try {
      var d = JSON.parse(localStorage.getItem(CHAVE) || "{}");
      if (d.criado && Date.now() - d.criado > VALIDADE_MS) return {};
      return d;
    } catch (e) { return {}; }
  }

  function gravar(d) {
    try { localStorage.setItem(CHAVE, JSON.stringify(d)); } catch (e) { /* navegação privada */ }
  }

  var MARCA = document.documentElement.getAttribute("data-marca") || "";

  var params = new URLSearchParams(location.search);
  var gclid = params.get("gclid");
  var dados = ler();

  if (gclid && gclid !== dados.gclid) {
    dados = { codigo: gerarCodigo(), gclid: gclid, criado: Date.now(), enviado: false };
  } else if (!dados.codigo) {
    dados = { codigo: gerarCodigo(), gclid: "", criado: Date.now(), enviado: false };
  }
  gravar(dados);

  if (ENDPOINT && dados.gclid && !dados.enviado) {
    try {
      fetch(ENDPOINT, {
        method: "POST",
        mode: "no-cors",
        keepalive: true,
        headers: { "Content-Type": "text/plain;charset=utf-8" },
        body: JSON.stringify({ codigo: dados.codigo, gclid: dados.gclid, pagina: location.pathname })
      });
      dados.enviado = true;
      gravar(dados);
    } catch (e) { /* segue sem registrar */ }
  }

  function avisarGTM(servico) {
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({
      event: "whatsapp_click",
      servico: servico || "",
      origem_anuncio: dados.gclid ? "google_ads" : "outra"
    });
    // Meta Pixel (só age se o pixel estiver instalado e com consentimento): lead de contato.
    if (typeof fbq === "function") fbq("track", "Contact");
  }

  // Páginas de serviço: formulário curto que abre o WhatsApp com a mensagem pronta.
  // O envio passa por um link wa.me real (#wa-envio) para o acionador de clique
  // em links do GTM continuar contando a conversão "Contato".
  var form = document.getElementById("form-agendar");
  var envio = document.getElementById("wa-envio");
  if (form && envio) {
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var nome = form.nome.value.trim().replace(/\s+/g, " ");
      var proc = form.procedimento.value;
      var tel = form.telefone ? form.telefone.value.trim().replace(/\s+/g, " ") : "";
      var aviso = document.getElementById("form-aviso");
      if (nome.length < 2) {
        aviso.textContent = "Informe seu nome para continuar.";
        form.nome.focus();
        return;
      }
      var pedido = proc === "uma avaliação" ? "agendar uma avaliação"
        : proc.indexOf("consulta") === 0 ? "agendar uma " + proc : "agendar uma avaliação de " + proc;
      // "Cliquei no anúncio" só quando a visita veio de um anúncio (gclid guardado).
      var msg = dados.gclid
        ? "Olá, tudo bem? Me chamo " + nome + ". Cliquei no anúncio da " + MARCA + " no Google e gostaria de " + pedido + "."
        : "Olá, tudo bem? Me chamo " + nome + ". Gostaria de " + pedido + " na " + MARCA + ".";
      if (tel) msg += " Meu telefone para contato: " + tel + ".";
      msg += " (cód. " + dados.codigo + ")";
      envio.href = "https://wa.me/" + envio.href.split("wa.me/")[1].split("?")[0] + "?text=" + encodeURIComponent(msg);
      avisarGTM(proc);
      aviso.textContent = fora ? "Abrindo o WhatsApp… A equipe responde a partir das 8h do próximo dia útil." : "Abrindo o WhatsApp…";
      envio.click();
    });
  }

  // Aviso fora do horário (seg a sex, 8h às 19h, horário de João Pessoa, UTC-3 sem horário de verão).
  var agora = new Date(Date.now() - 3 * 60 * 60 * 1000);
  var dia = agora.getUTCDay(), hora = agora.getUTCHours();
  var fora = dia === 0 || dia === 6 || hora < 8 || hora >= 19;
  if (fora) {
    var avisos = document.querySelectorAll("[data-fora-horario]");
    for (var k = 0; k < avisos.length; k++) avisos[k].hidden = false;
  }

  var links = document.querySelectorAll("a[data-wa]");
  for (var i = 0; i < links.length; i++) {
    var a = links[i];
    try {
      var url = new URL(a.href);
      var texto = url.searchParams.get("text") || "";
      // encodeURIComponent (e não searchParams.set) para os espaços virarem %20, não "+".
      a.href = url.origin + url.pathname + "?text=" +
        encodeURIComponent(texto + " (cód. " + dados.codigo + ")");
    } catch (e) { /* mantém o link original */ }

    a.addEventListener("click", function (ev) {
      avisarGTM(ev.currentTarget.getAttribute("data-servico"));
    });
  }
  // Fotos da vitrine: clique abre a foto ampliada. Fecha no X, fora da foto ou com Esc.
  var fotos = document.querySelectorAll(".galeria img, .hero-foto img");
  if (fotos.length) {
    var caixa = document.createElement("div");
    caixa.className = "lupa";
    caixa.setAttribute("role", "dialog");
    caixa.setAttribute("aria-modal", "true");
    caixa.hidden = true;
    caixa.innerHTML = '<button type="button" class="lupa-fechar" aria-label="Fechar">×</button>' +
      '<figure><img alt=""><figcaption></figcaption></figure>';
    document.body.appendChild(caixa);
    var grande = caixa.querySelector("img");
    var legenda = caixa.querySelector("figcaption");
    var origem = null;
    var fechar = function () {
      caixa.hidden = true;
      document.body.classList.remove("lupa-aberta");
      if (origem) origem.focus();
    };
    var abrir = function (img) {
      origem = img;
      grande.src = img.currentSrc || img.src;
      grande.alt = img.alt;
      var fig = img.closest("figure");
      var cap = fig && fig.querySelector("figcaption");
      legenda.textContent = cap ? cap.textContent : img.alt;
      caixa.hidden = false;
      document.body.classList.add("lupa-aberta");
      caixa.querySelector(".lupa-fechar").focus();
    };
    for (var j = 0; j < fotos.length; j++) {
      var f = fotos[j];
      f.setAttribute("tabindex", "0");
      f.setAttribute("role", "button");
      f.setAttribute("aria-label", "Ampliar foto: " + f.alt);
      f.addEventListener("click", function (ev) { abrir(ev.currentTarget); });
      f.addEventListener("keydown", function (ev) {
        if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); abrir(ev.currentTarget); }
      });
    }
    caixa.addEventListener("click", function (ev) { if (ev.target !== grande) fechar(); });
    document.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && !caixa.hidden) fechar(); });
  }
  // Página /links/: selo "Aberto agora / Fechado" (seg a sex, 8h às 19h, horário de
  // João Pessoa) e aviso de recesso que some sozinho depois da data.
  var status = document.getElementById("lk-status");
  if (status) {
    try {
      var partes = {};
      new Intl.DateTimeFormat("en-CA", {
        timeZone: "America/Fortaleza", year: "numeric", month: "2-digit", day: "2-digit",
        hour: "2-digit", minute: "2-digit", weekday: "short", hour12: false
      }).formatToParts(new Date()).forEach(function (p) { partes[p.type] = p.value; });
      var hoje = partes.year + "-" + partes.month + "-" + partes.day;
      var min = (parseInt(partes.hour, 10) % 24) * 60 + parseInt(partes.minute, 10);
      var recesso = (status.getAttribute("data-recesso") || "").split(",");
      var aberto = recesso.indexOf(hoje) === -1 &&
        ["Mon", "Tue", "Wed", "Thu", "Fri"].indexOf(partes.weekday) !== -1 && min >= 480 && min < 1140;
      status.textContent = aberto ? "Aberto agora" : "Fechado agora · deixe sua mensagem";
      status.className = "lk-status " + (aberto ? "aberto" : "fechado");
      status.hidden = false;
      var aviso = document.querySelector(".lk-recesso");
      if (aviso && hoje > aviso.getAttribute("data-ate")) aviso.hidden = true;
    } catch (e) { /* navegador antigo: sem selo */ }
  }

  // Banner de consentimento (LGPD) — Consent Mode v2 avançado.
  // O padrão "negado" e a restauração do aceite salvo ficam no <head> (gerar_site.py).
  // Aqui só mostramos a faixa na 1ª visita e tratamos os cliques.
  var cbEl = document.getElementById("consent-banner");
  if (cbEl) {
    var CB_KEY = "guadalupe_consent";
    var cbSaved = null;
    try { cbSaved = localStorage.getItem(CB_KEY); } catch (e) { cbSaved = null; }
    if (!cbSaved) {
      cbEl.hidden = false;
      var cbAceitar = document.getElementById("consent-accept");
      var cbRecusar = document.getElementById("consent-reject");
      if (cbAceitar) cbAceitar.addEventListener("click", function () {
        try { localStorage.setItem(CB_KEY, "granted"); } catch (e) { /* navegação privada */ }
        if (typeof gtag === "function") {
          gtag("consent", "update", { ad_storage: "granted", ad_user_data: "granted", ad_personalization: "granted", analytics_storage: "granted" });
        }
        window.dataLayer = window.dataLayer || [];
        window.dataLayer.push({ event: "consent_granted" });
        if (typeof fbq === "function") fbq("consent", "grant");
        cbEl.hidden = true;
      });
      if (cbRecusar) cbRecusar.addEventListener("click", function () {
        try { localStorage.setItem(CB_KEY, "denied"); } catch (e) { /* navegação privada */ }
        cbEl.hidden = true;
      });
    }
  }
})();

/* Menu no celular, topo com sombra ao rolar e revelar ao rolar. */
(function () {
  "use strict";
  var raiz = document.documentElement;
  var btn = document.querySelector(".menu-btn");
  var menu = document.getElementById("menu-principal");
  if (btn && menu) {
    raiz.classList.add("menu-pronto");
    btn.hidden = false;
    var abrir = function (sim) {
      menu.classList.toggle("aberto", sim);
      btn.setAttribute("aria-expanded", String(sim));
      btn.setAttribute("aria-label", sim ? "Fechar menu" : "Abrir menu");
    };
    btn.addEventListener("click", function () { abrir(btn.getAttribute("aria-expanded") !== "true"); });
    menu.addEventListener("click", function (e) { if (e.target.closest("a")) abrir(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") abrir(false); });
    document.addEventListener("pointerdown", function (e) { if (!e.target.closest(".topo")) abrir(false); });
  }

  var topo = document.querySelector(".topo");
  if (topo) {
    var marcar = function () { topo.classList.toggle("rolou", window.scrollY > 8); };
    window.addEventListener("scroll", marcar, { passive: true });
    marcar();
  }

  if (!("IntersectionObserver" in window)) return;
  if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var alvos = document.querySelectorAll(".revela, .etapas li, .eq-card, .aval, details, .secao h2, .galeria li, .foto-contato, .cartao-rt");
  raiz.classList.add("js-revela");
  var obs = new IntersectionObserver(function (itens) {
    itens.forEach(function (it) {
      if (it.isIntersecting) { it.target.classList.add("visivel"); obs.unobserve(it.target); }
    });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
  alvos.forEach(function (el) {
    el.classList.add("revela");
    var irmaos = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
    el.style.setProperty("--atraso", Math.min(irmaos, 5) * 0.07 + "s");
    obs.observe(el);
  });
})();
