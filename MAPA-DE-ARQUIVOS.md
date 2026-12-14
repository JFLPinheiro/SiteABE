# Mapa de arquivos — Norte E.P.I.S

Versão da estrutura: **0.4.0 · 10/12/2026** (0.4.0 acrescenta `fonts/`, `img/produtos/`, `_icones.html` e `gerar_ilustracoes.py`) (substitui a estrutura de 0.1.x/0.2.0, em que o `index.html` ficava na raiz).

```text
/
├── .github/workflows/
│   └── publicar-github-pages.yml   ← build + publicação automática no GitHub Pages
├── dados/                           ← CONTEÚDO (edite aqui)
│   ├── site.json                    ← marca, contatos, domínio, indexação, versão
│   ├── categorias.json              ← categorias: ordem, slug (URL), texto
│   └── produtos/<id>.json           ← um arquivo por produto (painel /admin)
├── src/                             ← CÓDIGO-FONTE
│   ├── paginas/                     ← uma página por arquivo (modelos Jinja2)
│   │   ├── index.html               → dist/index.html
│   │   ├── produtos.html            → dist/produtos.html (catálogo com busca)
│   │   ├── categoria.html           → dist/produtos/<slug>.html (9 páginas)
│   │   ├── produto.html             → dist/produtos/<id>.html (1 por produto)
│   │   ├── sobre.html, contato.html, privacidade.html, 404.html
│   ├── templates/                   ← partes reutilizadas em todas as páginas
│   │   ├── base.html                ← <head>, SEO, scripts
│   │   ├── _header.html, _footer.html, _dialogos.html
│   │   ├── _macros.html             ← componentes: card, vitrine, filtros, trilha, faixa CA
│   │   ├── _icones.html             ← ícones de linha
│   │   └── _icone_whatsapp.svg
│   ├── static/                      ← copiado como está para dist/
│   │   ├── admin/                   ← painel administrativo (index.html + config.yml)
│   │   ├── css/site.css
│   │   ├── js/site.js               ← menu, orçamento, filtro do catálogo
│   │   ├── fonts/                   ← Poppins (woff, licença OFL)
│   │   ├── img/                     ← logos, ícones de categoria, og
│   │   ├── img/produtos/            ← ilustrações por produto
│   │   ├── img/produtos/fotos/      ← fotos enviadas pelo painel (otimizadas no build)
│   │   └── favicon.ico
│   ├── servidor/htaccess.txt        ← vira dist/.htaccess (Hostinger/Apache)
│   └── referencias/logo-original.jpg← histórico, não publicado
├── ferramentas/
│   ├── build.py                     ← gera dist/ (valida dados, SEO, sitemap)
│   └── gerar_ilustracoes.py         ← recria as ilustrações SVG dos produtos
├── dist/                            ← GERADO — não editar, não versionar (.gitignore)
├── versoes/                         ← registros datados de entregas e auditorias
├── wrangler.jsonc                   ← hospedagem na Cloudflare (build + pasta dist/)
├── requirements.txt                 ← dependências: Jinja2 e Pillow
├── .gitignore
├── CHANGELOG.md
├── DECISOES-DO-PROJETO.md
├── MAPA-DE-ARQUIVOS.md
└── README.md
```

## Arquivos gerados automaticamente em dist/

| Arquivo | Origem |
|---|---|
| `js/config.js` | `dados/site.json` (marca, WhatsApp, modo demonstração) |
| `js/catalogo.js` | `dados/produtos.json` |
| `robots.txt` | bloqueia tudo se `"indexar": false`; libera e aponta o sitemap se `true` |
| `sitemap.xml` | só quando `"indexar": true` e `"dominio"` preenchido |
| `.htaccess` | `src/servidor/htaccess.txt` |

## URLs públicas

| URL | Desde |
|---|---|
| `index.html` | 0.1.0 |
| `produtos/calcado.html`, `luva`, `respirador`, `auditiva`, `oculos`, `vestimenta`, `capacete`, `altura` | 0.1.0 (mantidas) |
| `produtos/acessorios.html` | 0.3.0 |
| `produtos.html`, `sobre.html`, `contato.html`, `privacidade.html`, `404.html` | 0.3.0 |
| `produtos/<id-do-produto>.html` (27) | 0.3.0 |
| `index.html?item=<id>` e `?categoria=<slug>` (links de 0.2.0) | redirecionam para as páginas novas |

Regras: não renomear `id` de produto nem `slug` de categoria depois de publicado (quebra links e posição no Google). Se for inevitável, criar redirecionamento 301 no `.htaccess`.

## Procedimento para cada alteração

1. `git pull` / conferir que a cópia local é a mais recente.
2. Editar `dados/` ou `src/`.
3. `python ferramentas/build.py --servir` e testar.
4. Atualizar `CHANGELOG.md` (e `DECISOES-DO-PROJETO.md` se mudar um padrão).
5. Commit e push (GitHub Pages publica sozinho) ou envio de `dist/` para a Hostinger.
