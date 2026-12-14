# CHANGELOG

## [2026-12-14] — Versão 0.5.1
### Adicionado
- `wrangler.jsonc`: configuração para hospedar na **Cloudflare (Workers Static Assets)**. O `npx wrangler deploy` do Workers Builds passa a rodar `python ferramentas/build.py` e publicar a pasta `dist/`, com a página 404 do site.
### Motivo
- O deploy na Cloudflare falhava com "Could not detect a directory containing static files": o site é gerado em `dist/` e a Cloudflare não sabia rodar o build nem onde estavam os arquivos.
### Impacto
- Nenhuma mudança no site. O GitHub Pages continua funcionando em paralelo.
- O campo `name` do `wrangler.jsonc` precisa ser igual ao nome do Worker no painel da Cloudflare (definido como `siteabe`).
### Testes
- Build local sem erros (43 páginas); configuração conferida com a documentação do Wrangler. O deploy real depende do painel da Cloudflare.
### Publicação e reversão
- Pull request, sem merge até autorização. Reverter: remover `wrangler.jsonc`.

## [2026-12-14] — Versão 0.5.0
### Adicionado
- **Painel administrativo em `/admin`** (Sveltia CMS, gratuito, compatível com Decap CMS): criar, alterar e remover produtos — nome, categoria, referência, unidade, **preço**, destaque, descrição, **foto**, marca, CA, material e tamanhos. Arquivos: `src/static/admin/index.html` e `src/static/admin/config.yml`.
- **Preço** opcional por produto: aparece no card, na página do produto, no orçamento e na mensagem do WhatsApp; sem preço continua "Sob consulta".
- Otimização automática das fotos enviadas: reduz para 900 px e converte em WebP no build (Pillow). Pasta das fotos: `src/static/img/produtos/fotos/`.
- `robots.txt` bloqueia `/admin/` quando a indexação for ligada.
### Alterado
- `dados/produtos.json` foi dividido em **um arquivo por produto**: `dados/produtos/<id>.json` (o nome do arquivo é o id e a URL). Conteúdo igual ao anterior, com o campo `preco` vazio.
- `ferramentas/build.py`: lê a pasta de produtos, valida preço e fotos, filtro `brl` (R$ 1.234,56), publica a foto otimizada.
- `src/templates/_macros.html`, `src/paginas/produto.html`, `src/static/js/site.js`, `src/static/css/site.css` (só o texto do preço; layout igual).
- `requirements.txt`: Pillow.
### Motivo
- Permitir que o cliente altere produtos, preços e fotos sem mexer no código. Hospedagem mantida no GitHub Pages (escolha do usuário).
### Impacto
- Visual igual. Nenhum preço foi cadastrado: todos os produtos continuam "Sob consulta" até serem preenchidos no painel.
- Com o painel em uso, cada "Salvar" publica o site automaticamente (ou cria pedido de aprovação, se o modo editorial for ligado).
### Testes
- Build com 27 produtos lidos da pasta; teste com preço (R$ 89,90 no card, na página, no orçamento e na mensagem) e foto de 3000×2400 px reduzida para WebP de 900 px; sem erros de JavaScript. Configuração do painel validada (YAML). Login no painel depende do token/Authenticator e não foi testado aqui.
### Publicação e reversão
- **Não publicado.** Pull request aberto sem merge, aguardando autorização. Inclui também a 0.4.1 (somente entrega).
- Reverter: fechar o PR ou usar Revert após o merge.

## [2026-12-12] — Versão 0.4.1
### Alterado
- Removidas todas as informações de **retirada no local**: o atendimento passa a ser **somente com entrega** (pedido do usuário).
  - Orçamento: removida a escolha "Retirada no local / Entrega"; campos de cidade e CEP sempre visíveis; mensagem do WhatsApp sempre com "Recebimento: Entrega".
  - Contato: seção "Entrega" com um único bloco; "Endereço para retirada" passa a "Endereço".
  - Menu do topo e rodapé: "Entrega e retirada" → "Entrega".
  - Página inicial (benefício), página de produto (vantagens), Sobre, rodapé, descrição do site (`dados/site.json`) e descrição da página de contato (`ferramentas/build.py`).
- Arquivos: `src/templates/_dialogos.html`, `_header.html`, `_footer.html`; `src/paginas/index.html`, `produto.html`, `contato.html`, `sobre.html`; `src/static/js/site.js`; `dados/site.json`; `ferramentas/build.py`.
### Motivo
- A empresa vai trabalhar só com entrega.
### Impacto
- Nenhuma outra mudança de layout, produtos ou URLs. O endereço e o link "Ver no mapa" continuam na página de contato.
### Testes
- Build sem erros; nenhuma ocorrência de "retirada" nas páginas geradas; orçamento gera a mensagem com cidade/CEP; botão "Consultar entrega" abre o orçamento; sem erros de JavaScript.
### Publicação e reversão
- Publicação automática ao entrar na `main` (GitHub Actions). Reverter: botão Revert do pull request.

## [2026-12-10] — Versão 0.4.0
### Alterado
- **Visual de loja/catálogo** (pedido do usuário: estilo "Loja/catálogo", falta de fotos e "parece igual a antes"):
  - Cabeçalho de loja: busca grande, contato WhatsApp, botão "Meu orçamento" com contador; barra azul de categorias com nomes curtos; links institucionais no topo.
  - Página inicial: banner rotativo (3 slides, setas, pontos, pausa ao interagir, respeita "reduzir movimento"), faixa de benefícios, categorias em círculos, vitrines com rolagem lateral ("Mais procurados", "Calçados", "Vestimentas"), dois banners promocionais, faixa CA com botão.
  - Catálogo e categorias: filtro lateral de categorias (chips no celular), busca, ordenação (categoria, A→Z, Z→A, referência), grade de cards.
  - Card de produto: imagem grande, categoria, nome, referência, "Sob consulta", botão "Adicionar ao orçamento".
  - Página de produto: imagem grande, caixa "Preço sob consulta", quantidade com + e −, WhatsApp do item, vantagens, Descrição e Especificações, vitrine "Você também pode precisar".
  - Orçamento mostra miniatura de cada item.
- Fonte Poppins hospedada no próprio site (`src/static/fonts/`, ~34 KB), sem Google Fonts.
- `src/static/css/site.css` reescrito; `src/static/js/site.js` com banner, vitrines, ordenação, filtro por categoria e quantidade +/−.
### Adicionado
- 27 ilustrações próprias por produto em `src/static/img/produtos/` (botas, botinas, bota PVC, palmilha, máscara PFF2, plug, abafador, óculos, protetor facial, 4 luvas, aventais, blusão, colete, mangote, perneira, 3 toucas, cinta), marcadas "Imagem ilustrativa".
- Campo `ilustracao` em `dados/produtos.json`; campos `curto` e `ilustracao` em `dados/categorias.json`.
- `ferramentas/gerar_ilustracoes.py` (recria as ilustrações).
- `src/templates/_icones.html` (ícones de linha próprios).
- Build valida se a ilustração existe.
### Motivo
- Dar cara de loja de EPI e mudança visual perceptível, sem fotos reais ainda.
### Impacto
- Mesmas URLs e dados da 0.3.0. Nenhum preço, oferta ou estoque foi criado: tudo "Sob consulta".
- Quando houver foto real, basta preencher `"imagem"` no produto: ela substitui a ilustração automaticamente.
### Testes realizados
- 41 páginas abertas sem erro de JavaScript nem arquivo faltando.
- Sem rolagem horizontal em 360, 390 e 768 px em todas as páginas.
- Fluxos: busca ("bota" → 6), categoria lateral e chips (Luvas → 4), ordenação Z→A, quantidade +/− (3), contador do orçamento, banner (setas e pontos), menu móvel.
- Pendente: celular real, Safari, publicação.
### Publicação e reversão
- Igual à 0.3.0 (GitHub Actions ou conteúdo de `dist/` na Hostinger). Reverter: commit anterior.
### Próximos passos
- Fotos reais (substituem as ilustrações), marcas, CA e numerações.

## [2026-12-10] — Versão 0.3.0
### Alterado
- **Arquitetura profissional**: o site passa a ser gerado a partir de fonte separada da saída, no padrão dos geradores de site estático (Hugo/Eleventy/Jekyll).
  - Conteúdo em `dados/` (`site.json`, `categorias.json`, `produtos.json`).
  - Layout em modelos Jinja2 (`src/templates/` e `src/paginas/`), com componentes reutilizáveis (card, categoria, trilha, faixa CA).
  - JavaScript em arquivo próprio (`src/static/js/site.js`), não mais dentro do HTML/Python.
  - Site final gerado em `dist/` por `ferramentas/build.py` (substitui `ferramentas/gerar_paginas.py`).
- Contatos agora vêm de `dados/site.json` e são escritos no HTML no build (aparecem sem JavaScript e para o Google). `js/config.js` passa a ser gerado.
- Horário exibido como "8h às 18h" (mesmo dado de antes; dias da semana não informados).
### Adicionado
- Páginas separadas: `produtos.html` (catálogo com busca e filtro), `sobre.html`, `contato.html` (com entrega/retirada), `privacidade.html`, `404.html`.
- Página própria para cada um dos 27 produtos (`produtos/<id>.html`) com ficha técnica, quantidade, botão "Perguntar sobre este item" e itens relacionados.
- `produtos/acessorios.html` (todas as categorias com página).
- Seção "Mais procurados" na página inicial (campo `destaque` nos produtos).
- SEO automático ao definir o domínio: canonical, sitemap.xml, robots.txt liberado, JSON-LD (Store e BreadcrumbList), og:url/og:image absolutos. Hoje desligado (`indexar: false`).
- Validação de dados no build (IDs, categorias, imagens, WhatsApp, domínio).
- `.htaccess` para Hostinger: página 404, HTTPS, cache, compressão e cabeçalhos de segurança.
- Publicação automática no GitHub Pages (`.github/workflows/publicar-github-pages.yml`).
- `requirements.txt` (Jinja2), `.gitignore`, comando `--servir` para teste local.
- Suporte a foto de produto (`"imagem"`), com fallback para o ícone da categoria.
### Removido
- `index.html`, `produtos/*.html`, `css/`, `js/`, `img/` e `favicon.ico` da raiz: agora ficam em `src/static/` e são gerados em `dist/`.
- `ferramentas/gerar_paginas.py` (substituído por `build.py`).
- `img/logo-original.jpg` saiu da área publicada (movido para `src/referencias/`).
### Motivo
- Deixar o projeto no padrão usado profissionalmente: conteúdo separado do layout, componentes reutilizáveis, páginas individuais (melhor SEO local), build com validação e publicação automática.
### Impacto
- Visual igual ao 0.2.0, com navegação por páginas em vez de seções.
- Links antigos `index.html?item=` e `?categoria=` redirecionam para as páginas novas. URLs `produtos/<categoria>.html` mantidas.
- **GitHub Pages**: depois do push, mudar Settings › Pages › Source para "GitHub Actions"; até isso, o endereço publicado fica sem `index.html` na raiz.
- Lista de orçamento dos visitantes preservada (mesma chave `ab-orcamento-v1`).
### Testes realizados
- Build: 42 páginas, sem erros. Teste com domínio fictício: sitemap, robots, canonical e JSON-LD válidos.
- Chrome 1366 px e 390 px via servidor local: sem erros de console; busca (luva → 4), filtro, adicionar na página do produto com quantidade, mensagem do WhatsApp, redirecionamentos de links antigos.
- Pendente: celular real, Safari, GitHub Pages e Hostinger.
### Publicação e reversão
- Backup/commit da 0.2.0 antes. Publicar conforme README (GitHub Actions ou conteúdo de `dist/` na Hostinger).
- Reverter: restaurar o commit da 0.2.0 e voltar a Source do Pages para "Deploy from a branch".
### Próximos passos
- Fotos, marcas e CA dos produtos; domínio; CNPJ; texto institucional.

## [2026-12-10] — Versão 0.2.0
### Adicionado
- Novo logotipo Norte E.P.I.S em SVG vetorial, redesenhado a partir da proposta do Canva (design "Norte EPIS", pág. 1): `img/logo-norte-epis.svg` (completo), `img/logo-norte-epis-compacto.svg` (cabeçalho), `img/logo-norte-epis-branco.svg` (rodapé), `img/icone-norte-epis.svg`.
- `favicon.ico` (antes referenciado e inexistente), `img/apple-touch-icon.png`, `img/og-norte-epis.png` (compartilhamento).
- `css/site.css`: folha de estilos única para index e páginas de categoria.
- `ferramentas/gerar_paginas.py`: gera index.html e produtos/*.html a partir de dados/produtos.json.
- `img/acessorios.svg` (nova categoria Acessórios).
- Botão flutuante de WhatsApp, telefone/horário no topo, rodapé com contatos, bloco informativo sobre CA (NR-6), link "Ver no mapa".
- `versoes/2026-12-10-auditoria-v0.2.0.md`: auditoria completa e pendências.
### Alterado
- Identidade: Norte E.P.I.S como marca principal; "Araújo Brasílio Equipamentos de Segurança" mantido no Sobre e no rodapé. Título, descrição e mensagem do WhatsApp atualizados.
- Paleta oficial extraída do logo: azul #0F3479 e verde #3E9636; botões #277A2C com texto branco (contraste 5,38:1).
- Catálogo: 27 produtos (ABE-001 a ABE-027), agrupados por categoria, substituindo os 8 exemplos DEMO. Incorpora a proposta 0.1.5.
- `produtos/*.html`: viram páginas de categoria (mesmas URLs).
- Ícones das categorias recoloridos na nova paleta.
- `dados/produtos.json`: nomes/categorias da 0.1.5 + descrições/materiais da 0.1.4; fotos externas removidas.
- Faixa de demonstração única e controlada por `modoDemonstracao` em js/config.js.
### Removido
- `img/logo-hero.png`, `img/logo-rodape.png`, `img/logo-transparente.png`, `img/logo.webp` (logo antigo, ~450 KB). Continuam no commit anterior.
### Motivo
- Aplicar o novo logo e deixar o site com aparência profissional, coerente com uma empresa de EPI; corrigir os problemas da auditoria.
### Impacto
- Visual totalmente renovado. Peso das imagens de marca cai de ~450 KB para ~35 KB.
- Lista de orçamento salva com IDs DEMO antigos é descartada automaticamente (IDs não existem mais).
### Testes realizados
- Chrome 1366 px e 390 px: sem erros no console; busca ("bota" → 6), filtro (Luvas → 4), adicionar/quantidade, detalhe, mensagem do WhatsApp, `?item=`, `?categoria=`, botão flutuante.
- Pendente: teste em celular real, Safari e no GitHub Pages/Hostinger.
### Publicação e reversão
- Backup/commit antes. Enviar: index.html, favicon.ico, css/, js/, img/, produtos/, robots.txt.
- Reverter: restaurar o commit anterior (0.1.x).

## [2026-11-09] — Versão 0.1.4
### Adicionado
- 26 novos produtos no catálogo: máscara PFF2, botas, botinas, protetores auditivos, abafador, óculos, protetor facial, luvas, aventais, blusão, colete, mangote, perneira, toucas, cinta ergométrica e palmilha.
- Campo `imagem` nos produtos, com fotos representativas para calçados, luvas e proteção auditiva.
### Alterado
- `dados/produtos.json` atualizado com os novos itens.
- `index.html` deve receber os mesmos itens no `window.CATALOG` para exibição no catálogo.
### Motivo
- Ampliar o catálogo de EPIs disponíveis para consulta e orçamento.
### Impacto
- Aumenta o número de produtos exibidos no site; fotos provisórias permanecem nas categorias sem imagem própria.
### Próximos passos
- Substituir imagens provisórias por fotos reais de cada produto em `/img/`.
- Confirmar marcas, CA, tamanhos, referências e disponibilidade.
### Teste
- Abrir `index.html`, buscar por “bota”, “luva”, “protetor auditivo”, “avental” e “touca”.
- Conferir se os 26 novos produtos aparecem, abrem o detalhe e adicionam ao orçamento.
