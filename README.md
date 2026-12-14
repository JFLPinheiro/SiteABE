# Norte E.P.I.S — site

Site institucional e catálogo de EPIs da **Norte E.P.I.S** (Araújo Brasílio Equipamentos de Segurança), com orçamento pelo WhatsApp.

- Versão: **0.5.0 · 14/12/2026** (painel administrativo em `/admin`)
- Repositório: https://github.com/JFLPinheiro/SiteABE
- Tipo: site estático gerado por script (gerador próprio em Python + Jinja2)

## Como funciona

```
dados/*.json  +  src/paginas/*.html  +  src/templates/*.html
                         │
              python ferramentas/build.py
                         │
                       dist/   ← site pronto (é isso que vai para a internet)
```

Você edita **dados** e **modelos**. O script monta as páginas finais em `dist/`. **Nunca edite arquivos dentro de `dist/`**: a pasta é apagada e recriada a cada build.

## Primeira vez (no seu computador)

1. Instale o Python 3.10 ou mais novo (python.org).
2. Abra o terminal na pasta do projeto e rode:

```bash
pip install -r requirements.txt   # Jinja2 e Pillow
```

## Dia a dia

| Quero… | Edite | Depois |
|---|---|---|
| Mudar telefone, WhatsApp, e-mail, endereço, horário | `dados/site.json` | build |
| Adicionar/alterar/remover produto, preço e foto | **Painel `/admin`** ou `dados/produtos/<id>.json` | automático (painel) / build |
| Colocar foto em um produto | salve em `src/static/img/produtos/` e preencha `"imagem": "img/produtos/arquivo.webp"` | build |
| Destacar produto na vitrine "Mais procurados" | `"destaque": true` no produto (máx. 8) | build |
| Mudar textos do banner rotativo | `src/paginas/index.html` (blocos `slide`) | build |
| Mudar textos de uma página | `src/paginas/<página>.html` | build |
| Mudar topo, rodapé, card de produto | `src/templates/` | build |
| Mudar cores, espaçamentos | `src/static/css/site.css` | build |
| Mudar comportamento (orçamento, filtro) | `src/static/js/site.js` | build |

Gerar e testar:

```bash
python ferramentas/build.py            # gera dist/
python ferramentas/build.py --servir   # gera e abre http://127.0.0.1:8000
```

O build **valida** os dados antes de gerar (IDs duplicados, categoria inexistente, imagem que não existe, WhatsApp em formato errado) e para com uma mensagem clara se houver erro.

### Modelo de produto (`dados/produtos.json`)

```json
{
  "id": "bota-pvc",                       // minúsculas e hífen; vira a URL produtos/bota-pvc.html
  "nome": "Bota PVC",
  "categoria": "Calçados de segurança",   // igual ao "nome" em dados/categorias.json
  "referencia": "ABE-007",
  "unidade": "par",
  "destaque": false,
  "marca": "",
  "ca": null,                             // ex.: "12345" quando confirmado
  "material": "PVC",
  "imagem": null,                         // foto real, ex.: "img/produtos/bota-pvc.webp" (tem prioridade)
  "ilustracao": "img/produtos/bota-pvc.svg",  // ilustração usada enquanto não há foto
  "variacoes": ["Confirmar numeração e modelo"],
  "descricao": "Bota de segurança em PVC."
}
```

Fotos: 800×800 px, fundo branco, formato WebP, até ~80 KB. Use somente fotos próprias ou autorizadas pelo fabricante.

## Painel administrativo (`/admin`)

Endereço: **https://jflpinheiro.github.io/SiteABE/admin/** (ou `seudominio.com.br/admin/`).

Pelo painel dá para criar, alterar e remover produtos: **nome, categoria, referência, unidade, preço, destaque, descrição, foto, marca, CA, material e tamanhos**. O layout do site não é alterado pelo painel.

Como funciona: cada **Salvar** grava um commit na branch `main` do GitHub e o GitHub Actions gera e publica o site em 1–2 minutos. As fotos enviadas são reduzidas automaticamente para 900 px em WebP.

### Dar acesso a uma pessoa (uma vez)
1. A pessoa cria uma conta gratuita no GitHub.
2. No repositório: **Settings › Collaborators › Add people** → convidar com permissão **Write**.
3. A pessoa aceita o convite pelo e-mail.

### Entrar no painel
- **Opção A — Entrar com token (funciona já):** em `/admin`, clique em *Sign In with Token*; o link abre a página do GitHub com as permissões certas. Use um token *fine-grained* só para o repositório `SiteABE`, com **Contents: Read and write**. O token fica salvo no navegador.
- **Opção B — Botão "Entrar com GitHub" (mais simples para o cliente):** publique o **Sveltia CMS Authenticator** na Cloudflare (gratuito):
  1. Em https://github.com/sveltia/sveltia-cms-auth clique em **Deploy to Cloudflare** e anote o endereço do Worker (`https://sveltia-cms-auth.<seu-subdominio>.workers.dev`).
  2. No GitHub, crie o app de autenticação indicado no README do Authenticator, com o endereço de retorno `<endereço do Worker>/callback`, e cadastre as chaves no Worker (Settings › Variables).
  3. Em `src/static/admin/config.yml`, descomente `base_url:` e coloque o endereço do Worker. Faça commit.

### Aprovação antes de publicar (opcional)
Em `src/static/admin/config.yml`, descomente `publish_mode: editorial_workflow`. Cada alteração vira um pedido de aprovação (pull request) que só vai ao ar depois de aprovado.

### Regras para quem edita
- Preço em branco = **"Sob consulta"** no site.
- Fotos próprias ou autorizadas pelo fabricante; não usar imagens de outros sites.
- Não trocar o nome do arquivo/endereço de um produto já publicado (o painel não faz isso sozinho).
- CA: só o número válido, conferido no site do Ministério do Trabalho.

## Publicar

### GitHub Pages (automático)

1. Uma única vez: no GitHub, **Settings › Pages › Build and deployment › Source = GitHub Actions**.
2. Daí em diante, cada `git push` na branch `main` gera e publica o site sozinho (arquivo `.github/workflows/publicar-github-pages.yml`).
3. Acompanhe em **Actions**. Endereço: https://jflpinheiro.github.io/SiteABE/

### Cloudflare (Workers)

1. No painel da Cloudflare: **Workers & Pages › Create › Import a repository** → `JFLPinheiro/SiteABE`.
2. Nome do Worker: **`siteabe`** (igual ao `name` do `wrangler.jsonc`; se usar outro nome, altere o arquivo).
3. Build command: deixe **em branco** (o `wrangler.jsonc` já roda o build). Deploy command: `npx wrangler deploy`.
4. Cada push na `main` publica sozinho. Domínio próprio: **Settings › Domains & Routes**.
5. Ao usar domínio próprio, preencha `"dominio"` em `dados/site.json` e ajuste o `site_url` em `src/static/admin/config.yml`.

### Hostinger

1. Faça backup do `public_html` atual (Gerenciador de Arquivos › compactar › baixar).
2. Rode `python ferramentas/build.py` no seu computador.
3. Envie **o conteúdo** de `dist/` (não a pasta) para `public_html`, incluindo o arquivo oculto `.htaccess`.
4. Ative o SSL no painel antes: o `.htaccess` força HTTPS.
5. Teste no endereço final.

## Liberar para o Google (quando o domínio estiver pronto)

Em `dados/site.json`:

```json
"dominio": "https://www.seudominio.com.br",
"indexar": true,
"modoDemonstracao": false
```

Rode o build. Ele passa a gerar automaticamente: URL canônica, `sitemap.xml`, `robots.txt` liberado, dados estruturados (LocalBusiness/Store e trilhas de navegação) e Open Graph com endereço absoluto. Depois cadastre o domínio no Google Search Console e envie o sitemap.

## Backup e reversão

- Faça commit antes de cada alteração; para voltar: `git revert <commit>` ou restaure a pasta.
- Registre toda alteração no `CHANGELOG.md` e decisões em `DECISOES-DO-PROJETO.md`.
- Registros de entrega ficam em `versoes/`.

## Estrutura

Ver `MAPA-DE-ARQUIVOS.md`.

## Pendências antes de produção

- Fotos reais dos produtos; marca, CA e numeração de cada item.
- Domínio definitivo e e-mail com o nome da marca.
- CNPJ/razão social no rodapé (`"cnpj"` em `dados/site.json`) e política de privacidade definitiva (LGPD).
- Texto institucional (história, diferenciais, região atendida).
- Teste em celular real (Android e iPhone).
