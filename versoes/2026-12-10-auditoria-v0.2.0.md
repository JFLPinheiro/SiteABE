# Auditoria do site — 10/12/2026

Base auditada: repositório `SiteABE` (pacote `SiteABE-main.zip` nas Fontes), versão publicada 0.1.0 + config 0.1.2, mais a proposta não aplicada 0.1.5.
Resultado: versão **0.2.0**, com identidade Norte E.P.I.S.

## Problemas encontrados

| # | Área | Problema | Gravidade | Situação na 0.2.0 |
|---|------|----------|-----------|-------------------|
| 1 | Marca | O logo mostrava Norte EPIS, mas os textos, o título e a mensagem do WhatsApp diziam Araújo Brasílio. A marca estava misturada. | Alta | Corrigido: Norte E.P.I.S passa a ser a marca principal, e Araújo Brasílio aparece como empresa no Sobre e no rodapé. |
| 2 | Logo | Havia três PNGs grandes (~430 KB no total) com uma bússola em 3D e sombra, e o logo do topo também era usado girado como "arte" no destaque. | Alta | Corrigido: o logo do Canva foi redesenhado em SVG vetorial (6 a 24 KB) nas versões completa, compacta, branca e ícone. |
| 3 | Catálogo | O site exibia 8 exemplos genéricos (DEMO-001 a 008). Os 27 produtos reais das versões 0.1.4 e 0.1.5 nunca entraram no HTML. | Alta | Corrigido: os 27 produtos estão no catálogo, agrupados por categoria. |
| 4 | Aparência | As etiquetas "EXEMPLO DEMONSTRATIVO" em todos os cards e os avisos repetidos davam cara de rascunho. | Alta | Corrigido: só ficou uma faixa discreta, controlada por `modoDemonstracao`. |
| 5 | Acessibilidade | O botão verde #399b37 com texto escuro tinha contraste 4,37:1 (o AA pede 4,5) e o hover tinha 3,02:1. | Média | Corrigido: botões em #277A2C com texto branco (5,38:1) e foco amarelo visível. |
| 6 | Cores | Os ícones eram amarelos e laranja (paleta antiga), o site era verde e o logo é azul + verde. As cores não combinavam. | Média | Corrigido: a paleta vem do logo (azul #0F3479 e verde #3E9636), e os ícones foram recoloridos. |
| 7 | Páginas de produto | As 8 páginas `produtos/*.html` ainda usavam o visual amarelo antigo e mostravam itens DEMO. | Média | Corrigido: viraram páginas de categoria, mantendo as mesmas URLs. |
| 8 | Favicon | O `favicon.ico` era referenciado, mas não estava no repositório (erro 404). | Média | Corrigido: foram adicionados favicon.ico, ícone SVG e apple-touch-icon. |
| 9 | Compartilhamento | Não havia og:image: o link ficava sem imagem no WhatsApp e nas redes. | Média | Corrigido: `img/og-norte-epis.png` (1200×630). Falta a URL absoluta quando houver domínio. |
| 10 | Manutenção | O CSS (11 KB) estava duplicado em 9 arquivos, e os produtos ficavam em 4 lugares sincronizados à mão (JSON, CATALOG, cards e páginas). | Média | Corrigido: `css/site.css` compartilhado e gerador `ferramentas/gerar_paginas.py` lendo o JSON. |
| 11 | Conversão | Não havia botão fixo de WhatsApp nem telefone/horário no topo, e o rodapé não tinha contatos. | Média | Corrigido. |
| 12 | Confiança | Não havia nenhuma informação sobre CA/NR-6, que é um tema central para quem compra EPI. | Média | Corrigido: bloco informativo sobre CA, sem afirmar o CA de nenhum item. |
| 13 | Rodapé | Mostrava "Versão 0.1.0 · 02/11/2026" (desatualizado), sem logo e sem links úteis. | Baixa | Corrigido. |
| 14 | Imagens externas | O JSON 0.1.4 apontava para fotos hospedadas em sites de terceiros (Perplexity/CloudFront), sem autorização e sujeitas a quebrar. | Média | Removidas, conforme a decisão 0.1.5. |

## Pendências (dependem do cliente)

1. **Fotos reais dos produtos.** É o item que mais aumenta a credibilidade. Use fotos próprias ou autorizadas pelo fabricante, com fundo branco, 800×800 px, em WebP.
2. **Marca, CA e numeração de cada item.** Preencher `marca`, `ca` e `material` no `dados/produtos.json`.
3. **Domínio definitivo.** Com ele dá para fazer canonical, sitemap.xml, og:image absoluta, JSON-LD LocalBusiness e remover o `noindex`/robots.
4. **Confirmar a relação entre os nomes.** Norte E.P.I.S é nome fantasia da Araújo Brasílio? Ajustar o texto do Sobre e, se houver, colocar o CNPJ no rodapé.
5. **E-mail.** O domínio do e-mail (`araujobrasilioepi.com.br`) é diferente da marca. Avaliar um domínio/e-mail Norte EPIS na Hostinger.
6. **Política de privacidade definitiva (LGPD).** Precisa de responsável, contato e finalidades.
7. **Texto institucional.** Histórico, diferenciais e região atendida.
8. **Linhas Capacetes e Trabalho em altura.** Hoje aparecem "sob consulta". Cadastrar os itens se forem vendidos.

## Sugestões futuras

- Google Perfil da Empresa (Maps) com o mesmo nome, endereço e telefone do site.
- Página "Para empresas" com fluxo de compras recorrentes e lista de EPIs por função.
- Botão "Baixar catálogo em PDF" gerado a partir do JSON.
- Na migração para WordPress: tema leve (GeneratePress ou Astra) e produtos como tipo de post, mantendo as URLs `produtos/*.html` por redirecionamento 301.
