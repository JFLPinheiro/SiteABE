#!/usr/bin/env python3
"""Build do site Norte E.P.I.S (v0.4.0) — gera o site pronto para publicar em dist/.

Uso (na raiz do projeto):
    pip install -r requirements.txt      # uma vez (instala o Jinja2)
    python ferramentas/build.py          # gera dist/
    python ferramentas/build.py --servir # gera e abre um servidor local em http://127.0.0.1:8000

Fontes:
    dados/site.json        contatos, marca, domínio, indexação, versão
    dados/categorias.json  categorias (ordem, slug, texto)
    dados/produtos.json    produtos
    src/paginas/*.html     páginas (modelos Jinja2)
    src/templates/*.html   base, cabeçalho, rodapé e componentes
    src/static/            CSS, JS, imagens e favicon (copiados como estão)

Nunca edite arquivos dentro de dist/: são apagados e recriados a cada build.
"""
import json
import os
import re
import shutil
import sys
from datetime import date
from pathlib import Path
from urllib.parse import quote

try:
    from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
except ImportError:
    sys.exit('Jinja2 não instalado. Rode: pip install -r requirements.txt')

RAIZ = Path(__file__).resolve().parent.parent
SRC, DADOS, DIST = RAIZ / 'src', RAIZ / 'dados', RAIZ / 'dist'
erros, avisos = [], []


def ler(nome):
    with open(DADOS / nome, encoding='utf-8') as f:
        return json.load(f)


# ---------------------------------------------------------------- dados
site = {k: v for k, v in ler('site.json').items() if not k.startswith('_')}
categorias = ler('categorias.json')
# Um arquivo por produto em dados/produtos/<id>.json (editados pelo painel /admin).
# O nome do arquivo é o id do produto e a URL da página (produtos/<id>.html).
produtos = []
for arq in sorted((DADOS / 'produtos').glob('*.json')):
    with open(arq, encoding='utf-8') as f:
        item = json.load(f)
    item['id'] = arq.stem
    produtos.append(item)

site['caminho_base'] = os.environ.get('CAMINHO_BASE', site.get('caminho_base', '/'))  # GitHub Pages: /SiteABE/
site['whatsapp_ok'] = bool(re.fullmatch(r'55[1-9]\d{9,10}', site.get('whatsapp', '')))
site['telefone_digitos'] = '55' + re.sub(r'\D', '', site.get('telefone', '')) if site.get('telefone') else ''
dominio = site.get('dominio', '').strip().rstrip('/')
if dominio and not dominio.startswith('https://'):
    erros.append('site.json: "dominio" deve começar com https:// (ex.: https://www.norteepis.com.br)')
if site.get('whatsapp') and not site['whatsapp_ok']:
    erros.append('site.json: "whatsapp" deve ser 55 + DDD + número, só dígitos')
if site.get('indexar') and not dominio:
    erros.append('site.json: "indexar": true exige "dominio" preenchido')

# --------------------------------------------------- validação de produtos
slugs = {c['slug'] for c in categorias}
por_nome = {c['nome']: c for c in categorias}
ids = set()
for p in produtos:
    pid = p.get('id', '')
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', pid):
        erros.append(f'produto "{pid}": id deve ter só letras minúsculas, números e hífen')
    if pid in ids:
        erros.append(f'produto "{pid}": id duplicado')
    if pid in slugs:
        erros.append(f'produto "{pid}": id igual ao de uma categoria (conflito de URL)')
    ids.add(pid)
    if p['categoria'] not in por_nome:
        erros.append(f'produto "{pid}": categoria "{p["categoria"]}" não existe em categorias.json')
        continue
    p['icone'] = por_nome[p['categoria']]['slug']
    for campo in ('imagem', 'ilustracao'):  # o painel grava caminhos com "/" no início
        if p.get(campo):
            p[campo] = p[campo].lstrip('/')
    if p.get('preco') in ('', None):
        p['preco'] = None
    elif not isinstance(p['preco'], (int, float)) or p['preco'] < 0:
        erros.append(f'produto "{pid}": preço inválido ({p["preco"]!r})')
    if p.get('imagem') and not (SRC / 'static' / p['imagem']).exists():
        erros.append(f'produto "{pid}": imagem "{p["imagem"]}" não encontrada em src/static/')
    if p.get('ilustracao') and not (SRC / 'static' / p['ilustracao']).exists():
        erros.append(f'produto "{pid}": ilustração "{p["ilustracao"]}" não encontrada em src/static/')
    if not p.get('ca'):
        avisos.append(pid)

if erros:
    print('\nERROS — corrija antes de publicar:')
    for e in erros:
        print('  ✗', e)
    sys.exit(1)

ordem = {c['nome']: i for i, c in enumerate(categorias)}
produtos.sort(key=lambda p: (ordem[p['categoria']], p['referencia']))
for c in categorias:
    c['total'] = sum(1 for p in produtos if p['categoria'] == c['nome'])

# ------------------------------------------------------------- jinja
env = Environment(
    loader=FileSystemLoader([str(SRC / 'templates'), str(SRC / 'paginas')]),
    autoescape=select_autoescape(['html', 'svg']),
    undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True,
)
def brl(valor):
    """89.9 -> 'R$ 89,90'"""
    return 'R$ ' + f'{valor:,.2f}'.replace(',', '_').replace('.', ',').replace('_', '.')


env.filters['brl'] = brl
comum = dict(site=site, categorias=categorias, produtos=produtos, ano=date.today().year)
endereco_completo = ', '.join(x for x in [site.get('endereco'), site.get('cidade'), site.get('uf')] if x)
mapa_url = 'https://www.google.com/maps/search/?api=1&query=' + quote(endereco_completo) if site.get('endereco') else ''
paginas_sitemap = []


def negocio_local():
    """JSON-LD do negócio, só com dados reais preenchidos."""
    d = {'@context': 'https://schema.org', '@type': 'Store', 'name': site['marca'],
         'description': site['descricao'], 'url': dominio + '/', 'image': dominio + '/img/og-norte-epis.png',
         'logo': dominio + '/img/logo-norte-epis.svg'}
    if site.get('empresa'): d['legalName'] = site['empresa']
    if site.get('telefone'): d['telephone'] = '+' + site['telefone_digitos']
    if site.get('email'): d['email'] = site['email']
    if site.get('endereco'):
        d['address'] = {'@type': 'PostalAddress', 'streetAddress': site['endereco'], 'addressLocality': site.get('cidade', ''),
                        'addressRegion': site.get('uf', ''), 'addressCountry': 'BR'}
        if site.get('cep'): d['address']['postalCode'] = site['cep']
    return d


def trilha_ld(itens):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': nome, 'item': dominio + '/' + url} for i, (nome, url) in enumerate(itens)]}


def gerar(modelo, destino, titulo, descricao, pagina, nivel=0, json_ld=None, **extra):
    r = '../' * nivel
    if destino == '404.html':  # servida em qualquer pasta: precisa de caminho absoluto
        r = site.get('caminho_base') or '/'
    url_abs = f'{dominio}/{destino}' if dominio and destino != '404.html' else ''
    if url_abs.endswith('/index.html'):
        url_abs = url_abs[:-len('index.html')]
    html = env.get_template(modelo).render(
        **comum, r=r, titulo=titulo, descricao=descricao, pagina=pagina,
        url_absoluta=url_abs, base_absoluta=(dominio + '/') if dominio else '',
        json_ld=(json_ld or []) if dominio else [], mapa_url=mapa_url, **extra)
    html = re.sub(r'\n\s*\n+', '\n', html)  # remove linhas vazias
    alvo = DIST / destino
    alvo.parent.mkdir(parents=True, exist_ok=True)
    alvo.write_text(html, encoding='utf-8')
    if destino != '404.html':
        paginas_sitemap.append(url_abs)


# ------------------------------------------------------------- build
if DIST.exists():
    shutil.rmtree(DIST)
shutil.copytree(SRC / 'static', DIST)

# Fotos enviadas pelo painel: reduz para no máx. 900 px e converte para WebP (fotos de celular ficam leves).
try:
    from PIL import Image, ImageOps
except ImportError:
    Image = None
    print('   Aviso: Pillow não instalado — fotos publicadas sem otimização (pip install -r requirements.txt).')
for p in produtos:
    if not p.get('imagem') or Image is None:
        continue
    origem = SRC / 'static' / p['imagem']
    if origem.suffix.lower() not in ('.jpg', '.jpeg', '.png', '.webp'):
        continue
    destino_rel = str(Path(p['imagem']).with_suffix('')) + '-900.webp'
    with Image.open(origem) as im:
        im = ImageOps.exif_transpose(im).convert('RGB')
        im.thumbnail((900, 900))
        im.save(DIST / destino_rel, 'WEBP', quality=82, method=6)
    (DIST / p['imagem']).unlink(missing_ok=True)  # o original não vai para o site publicado
    p['imagem'] = destino_rel

M = site['marca']
gerar('index.html', 'index.html', f'{M} | Equipamentos de Proteção Individual (EPI) em {site["cidade"]}/{site["uf"]}',
      site['descricao'], 'inicio', json_ld=[negocio_local()] if dominio else None,
      destaques=[p for p in produtos if p.get('destaque')][:8])
gerar('produtos.html', 'produtos.html', f'Catálogo de EPIs | {M}',
      f'Catálogo com {len(produtos)} EPIs: calçados, luvas, máscaras, protetores auditivos, óculos e vestimentas. Orçamento pelo WhatsApp.', 'produtos')
gerar('sobre.html', 'sobre.html', f'Sobre | {M}', f'Conheça a {M} — {site["empresa"]}. Equipamentos de proteção individual para empresas e profissionais.', 'sobre')
gerar('contato.html', 'contato.html', f'Contato e orçamento | {M}',
      f'Fale com a {M}: WhatsApp {site.get("telefone", "")}, {endereco_completo}. Entrega sob consulta.', 'contato')
gerar('privacidade.html', 'privacidade.html', f'Privacidade | {M}', f'Aviso de privacidade do site {M}.', 'privacidade')
gerar('404.html', '404.html', f'Página não encontrada | {M}', 'Página não encontrada.', '404')

for c in categorias:
    itens = [p for p in produtos if p['categoria'] == c['nome']]
    gerar('categoria.html', f'produtos/{c["slug"]}.html', f'{c["nome"]} | {M}',
          f'{c["nome"]}: {c["texto"]} Solicite orçamento na {M}.', 'produtos', nivel=1,
          json_ld=[trilha_ld([('Início', ''), ('Produtos', 'produtos.html'), (c['nome'], f'produtos/{c["slug"]}.html')])],
          cat=c, itens=itens)

for p in produtos:
    rel = [x for x in produtos if x['categoria'] == p['categoria'] and x['id'] != p['id']][:4]
    gerar('produto.html', f'produtos/{p["id"]}.html', f'{p["nome"]} | {M}',
          f'{p["nome"]} — {p["descricao"]} Ref. {p["referencia"]}. Solicite orçamento pelo WhatsApp.', 'produtos', nivel=1,
          json_ld=[trilha_ld([('Início', ''), ('Produtos', 'produtos.html'), (p['categoria'], f'produtos/{p["icone"]}.html'),
                              (p['nome'], f'produtos/{p["id"]}.html')])],
          p=p, relacionados=rel)

# Arquivos gerados a partir dos dados
campos = ('id', 'nome', 'categoria', 'referencia', 'unidade', 'preco', 'marca', 'material', 'imagem', 'ilustracao')
(DIST / 'js' / 'catalogo.js').write_text(
    '/* Gerado por ferramentas/build.py a partir de dados/produtos.json — não editar */\nwindow.CATALOG=' +
    json.dumps([{k: p.get(k) for k in campos} for p in produtos], ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
cfg = {k: site.get(k) for k in ('marca', 'whatsapp', 'modoDemonstracao')}
(DIST / 'js' / 'config.js').write_text(
    '/* Gerado por ferramentas/build.py a partir de dados/site.json — não editar */\nwindow.SITE_CONFIG=' +
    json.dumps(cfg, ensure_ascii=False) + ';\n', encoding='utf-8')

if site.get('indexar') and dominio:
    hoje = date.today().isoformat()
    urls = ''.join(f'  <url><loc>{u}</loc><lastmod>{hoje}</lastmod></url>\n' for u in paginas_sitemap)
    (DIST / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding='utf-8')
    (DIST / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nDisallow: /admin/\n\nSitemap: {dominio}/sitemap.xml\n', encoding='utf-8')
else:
    (DIST / 'robots.txt').write_text('# Site em validação: indexação bloqueada (dados/site.json → "indexar": false)\nUser-agent: *\nDisallow: /\n', encoding='utf-8')

# .htaccess para Hostinger (Apache): página 404, HTTPS, cache e compressão
(DIST / '.htaccess').write_text((SRC / 'servidor' / 'htaccess.txt').read_text(encoding='utf-8'), encoding='utf-8')

total = len(list(DIST.rglob('*.html')))
print(f'OK — {total} páginas geradas em dist/ (versão {site["versao"]}).')
print(f'   {len(produtos)} produtos · {len(categorias)} categorias · indexação: {"LIGADA" if site.get("indexar") else "desligada"}'
      f' · domínio: {dominio or "não definido"}')
if avisos:
    print(f'   Aviso: {len(avisos)} produto(s) sem CA cadastrado.')

if '--servir' in sys.argv:
    import functools, http.server, webbrowser
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(DIST))
    print('Servindo em http://127.0.0.1:8000  (Ctrl+C para parar)')
    webbrowser.open('http://127.0.0.1:8000/')
    http.server.ThreadingHTTPServer(('127.0.0.1', 8000), handler).serve_forever()
