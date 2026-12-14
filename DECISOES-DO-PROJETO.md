# Decisões do projeto
## 2026-11-02 — versão 0.1.0
- HTML/CSS/JavaScript sem bibliotecas, catálogo e orçamento, sem checkout ou banco de dados.
- Página principal por seções nesta entrega, evitando duplicação institucional prematura. Sobre, contato e entrega possuem âncoras. Produtos têm arquivos HTML próprios. Privacidade aparece em diálogo preliminar, não como política jurídica definitiva.
- Paleta aprovada no pedido: amarelo #FFB800, destaque #FFC928, grafite #242424, cinzas e branco. Paleta não é amostragem oficial do logo.
- Logo recortado da captura; original preservado. Nenhuma reprodução de conteúdo dos concorrentes.
- Referências de arquitetura: lojadoepi.com.br, superepi.com.br e prometalepis.com.br. Não copiar seus dados comerciais.
- Oito exemplos genéricos e ilustrações próprias; nenhum CA, marca, preço ou estoque inventado.
- Dados editoriais em dados/produtos.json; HTML e índice inline sincronizados manualmente nesta versão. Automatização de geração é melhoria futura, não funcionalidade já implementada.
- Configuração operacional centralizada em js/config.js no pacote. HTML avulso tem configuração embutida.
- LocalStorage armazena apenas IDs, quantidades e opção genérica de variação. Cidade/CEP/observações ficam em memória.
- Entrega e retirada sempre sob confirmação. Não há cálculo de frete ou confirmação de pedido.
- Não inferir localização da empresa pela localização do usuário.
- Sem sitemap/canonical/LocalBusiness até domínio e dados reais; noindex e robots.txt de demonstração não equivalem a proteção de acesso.
- Não há gravação automática neste projeto, deploy ou memória permanente garantida. Salvar os arquivos e estas decisões para continuidade.
- WordPress apenas em etapa posterior, com preservação de URLs e backup.

## 2026-12-10 — versão 0.2.0
- Marca principal do site: **Norte E.P.I.S**. "Araújo Brasílio Equipamentos de Segurança" aparece como empresa (Sobre e rodapé). Confirmar com o cliente se é nome fantasia/razão social.
- Logotipo oficial: SVG em `img/logo-norte-epis*.svg`, redesenhado da proposta do Canva (pág. 1). Fonte Poppins Bold convertida em curvas (não depende de fonte instalada). Espaço entre "Norte" e "E.P.I.S" para legibilidade. Cabeçalho usa a versão compacta; rodapé, a branca.
- Paleta oficial (substitui a amarela de 0.1.0): azul #0F3479 / #0A2152, verde #3E9636 (marca) e #277A2C (botões, texto branco). Foco em amarelo #F5B700.
- Sem fontes externas (Google Fonts) — desempenho e LGPD; texto em fonte do sistema.
- `css/site.css` compartilhado (estrutura recomendada pelas instruções do projeto). JS principal continua inline no index.
- `dados/produtos.json` é a fonte única dos produtos; rodar `python3 ferramentas/gerar_paginas.py` após editar. Não editar cards à mão.
- `produtos/*.html` = páginas de categoria (URLs preservadas). Detalhe de cada produto em diálogo no index (`index.html?item=ID`).
- Imagens de produto: ícone ilustrativo da categoria, marcado "Imagem ilustrativa", até haver foto própria/autorizada. Não usar fotos de terceiros por link.
- Bloco sobre CA é informativo (NR-6) e não afirma o CA de nenhum item.
- Mantidos: noindex, robots bloqueando, `modoDemonstracao: true`, sem LocalBusiness até domínio real.

## 2026-12-10 — versão 0.3.0
- **Arquitetura**: gerador estático próprio em Python + Jinja2. Fonte em `dados/` e `src/`; saída em `dist/` (não versionada). Nunca editar `dist/`.
- Escolha de Python/Jinja2 em vez de Eleventy/Astro: o usuário já usa Python, uma única dependência, sem Node. Migração para Eleventy continua possível (modelos Jinja ≈ Nunjucks).
- Páginas separadas (produtos, sobre, contato, privacidade) e uma página por produto, conforme a estrutura recomendada nas instruções do projeto. Substitui a decisão de 0.1.0 de página única por seções.
- Dados do negócio só em `dados/site.json`. Contatos renderizados no HTML no build (SEO e sem dependência de JS).
- SEO (canonical, sitemap, JSON-LD, robots liberado) é gerado automaticamente apenas com `dominio` + `indexar: true`. Mantém a decisão de não publicar dados estruturados antes do domínio real.
- Publicação: GitHub Pages via GitHub Actions; Hostinger por upload do conteúdo de `dist/` com `.htaccess`.
- Não renomear `id` de produto nem `slug` de categoria após publicação; se necessário, redirecionamento 301.
- Não inventar dados: horário mostra só o que foi informado (8h às 18h), sem dias da semana.

## 2026-12-10 — versão 0.4.0
- Estilo visual escolhido pelo usuário: **Loja/catálogo** (banner rotativo, barra de categorias, vitrines, filtro lateral).
- Sem fotos reais por enquanto: usar ilustrações próprias por produto (`img/produtos/`), sempre com o selo "Imagem ilustrativa". Foto real (`"imagem"`) tem prioridade sobre ilustração.
- Não criar preço, promoção, "oferta", estoque ou avaliação: preço aparece como "Sob consulta".
- Fonte Poppins hospedada localmente (licença OFL), coerente com o logotipo; continua sem Google Fonts.
- Nomes curtos de categoria (`curto`) para a barra de navegação e chips do celular.

## 2026-12-12 — versão 0.4.1
- **Somente entrega.** Não oferecer nem mencionar retirada no local em nenhuma página, mensagem ou texto (substitui as decisões anteriores sobre "entrega e retirada"). O endereço pode aparecer como informação de contato.

## 2026-12-14 — versão 0.5.0
- **Painel administrativo:** Sveltia CMS em `/admin`, com login via GitHub (token ou Sveltia CMS Authenticator na Cloudflare). Usuários do painel: equipe técnica e o cliente.
- **Hospedagem:** continua no GitHub Pages (decisão do usuário). Cloudflare (Workers Static Assets) é compatível com o build e fica como alternativa futura.
- **Produtos:** um arquivo por produto em `dados/produtos/<id>.json`; o nome do arquivo é a URL e não deve ser trocado após publicado.
- **Preço:** campo opcional; vazio = "Sob consulta". Preços só os informados pelo cliente.
- **Publicação:** Claude só faz merge/publica quando o usuário pedir. O painel publica direto na `main` quando estiver no ar; para exigir aprovação, ativar `publish_mode: editorial_workflow`.

## 2026-12-14 — versão 0.5.1
- Hospedagem também na **Cloudflare (Workers Static Assets)**, conectada ao repositório pelo usuário. Configuração em `wrangler.jsonc` (Worker `siteabe`, build `python ferramentas/build.py`, pasta `dist/`). GitHub Pages segue ativo até o usuário decidir qual manter.

