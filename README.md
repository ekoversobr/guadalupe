# Clínica Guadalupe: site e mensuração

Site estático da Clínica Guadalupe (Clínica de Desenvolvimento Infantil, João Pessoa - PB), publicado pelo GitHub Pages em https://www.clinicaguadalupejpa.com.br/. Gerenciado pela Eko Digital.

Mesmo motor do site da Eko Dental: site gerado por script, Google Tag Manager, conversão do Google Ads no clique do WhatsApp e código de atendimento ligado ao GCLID para conversões offline.

## Páginas
| Endereço | Uso |
|---|---|
| `/` | Vitrine institucional |
| `/avaliacao/` | Landing page principal de leads (URL final padrão das campanhas) |
| `/<servico>/` | Uma landing page por serviço; também usadas como sitelinks |
| `/links/` | Link da bio do Instagram (noindex, fora do sitemap). Textos em `LINKS` e `SERVICOS_LINKS` no conteudo.py |
| `/privacidade/` | Política de privacidade (LGPD) |

## Status
- [x] Motor do site, script do WhatsApp, Apps Script da planilha e modelo do GTM adaptados
- [ ] Dados da clínica em `_fonte/conteudo.py` (o gerador lista o que falta)
- [ ] Logo em `assets/` e cores da marca em `assets/site.css` (a cor atual é provisória, tirada do Código de Cultura)
- [ ] Contêiner GTM, GA4 e conta Google Ads da Guadalupe
- [ ] Planilha de leads + App da Web do Apps Script (`ENDPOINT` em `assets/site.js`)
- [ ] GitHub Pages ligado (Settings > Pages > branch `main`, pasta raiz)

## Como editar
Os textos ficam em `_fonte/conteudo.py`. Depois de editar, rode na raiz:

```
python3 _fonte/gerar_site.py
```

O script reescreve todos os HTML. Não edite os HTML gerados à mão: a próxima geração apaga a mudança. Estilos em `assets/site.css`, comportamento em `assets/site.js`. Enquanto faltar campo obrigatório, o script para e lista o que falta.

Ao trocar de domínio, mude `url_base` em `_fonte/conteudo.py` e gere de novo.

## Mensuração
- **GTM**: contêiner `GTM-TLVG8JJH` (em `CLINICA["gtm"]`). O `_fonte/gtm-ga4-template.json` já está com os IDs reais: GA4 `G-M1ZZJ1JGC9` (propriedade 569423546) na variável "CONST - GA4 ID". Ao replicar para outro cliente, trocar só esse ID.
- **Google Ads**: criar a conversão "Contato - Botão WPP" (tag de conversão do Google Ads no GTM) disparando no clique em links `wa.me`. Mede intenção de contato, não conversa nem agendamento.
- **Código de atendimento**: `assets/site.js` gera um código (ex.: GD7F3K, sempre começa com GD) para quem chega por anúncio (`gclid`), coloca o código no fim da mensagem do WhatsApp e envia o evento `whatsapp_click` (com `servico` e `origem_anuncio`) ao dataLayer.
- **Planilha**: criar "Eko Digital | Clínica Guadalupe – Controle de Leads e Agendamentos (Google Ads)" com a aba "Cliques do site" (colunas: código, GCLID, data, página). Instalar `_fonte/apps-script-planilha.gs` (passo a passo no topo do arquivo) e colar a URL `/exec` em `ENDPOINT`. A recepção anota o código que chega no WhatsApp; agendamentos voltam ao Google Ads como conversão offline.

## Regras de conteúdo
- Público dos anúncios e do site: pais e responsáveis. Linguagem acolhedora, sem promessa de cura ou garantia de resultado (Código de Cultura, regra 100).
- Manter nome, profissão e registro profissional da responsável técnica em todas as páginas.
- Sem fotos de pacientes. Imagens de crianças atendidas só com autorização específica para divulgação (regra 83).
- Uso de nome e foto de profissionais só com autorização (regra 98).
- Não pedir dados de saúde nem dados da criança em formulários ou URLs, nem enviá-los a ferramentas de anúncio ou analytics.
- Google Ads: saúde é categoria restrita para anúncios personalizados. Não usar listas de remarketing nem segmentos baseados em condição de saúde.
- Textos técnicos sobre os serviços passam pela revisão de profissional da área e aprovação da Direção Geral antes de publicar (regras 95 e 102).

## Cloudflare (desde 2026-12-16)
- `python3 _fonte/gerar_site.py` gera as páginas na raiz e monta `dist/` (só o que vai ao ar, sem `_fonte`).
- `npx wrangler deploy` publica `dist/` no Worker `guadalupe` (https://guadalupe.ekoversobr.workers.dev).
- Enquanto o domínio não passar para o Cloudflare, o GitHub Pages (raiz + CNAME) continua servindo `www.clinicaguadalupejpa.com.br`.
