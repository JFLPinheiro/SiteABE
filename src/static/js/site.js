/* Norte E.P.I.S — script do site (todas as páginas)
 * Depende de: js/config.js (window.SITE_CONFIG) e js/catalogo.js (window.CATALOG), gerados pelo build.
 * Funções: menu móvel, lista de orçamento (localStorage), filtro do catálogo, mensagem para WhatsApp.
 */
(() => {
  'use strict';
  const $ = (s, el = document) => el.querySelector(s);
  const all = (s, el = document) => [...el.querySelectorAll(s)];
  const config = window.SITE_CONFIG || {};
  const products = window.CATALOG || [];
  const KEY = 'ab-orcamento-v1'; // manter a chave: preserva listas já salvas pelos visitantes
  const waOk = () => /^55[1-9]\d{9,10}$/.test(config.whatsapp || '');
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const clean = s => String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
  const find = id => products.find(p => p.id === id);
  // caminho até a raiz do site, a partir do CSS já carregado (funciona em subpastas e no GitHub Pages)
  const cssHref = ($('link[rel="stylesheet"][href*="css/site.css"]') || {}).getAttribute?.('href') || 'css/site.css';
  const ROOT = cssHref.split('css/site.css')[0];

  /* ---------- Avisos ---------- */
  let timer;
  function notify(text) {
    const box = $('#status');
    if (!box) return;
    box.textContent = text;
    clearTimeout(timer);
    timer = setTimeout(() => { box.textContent = ''; }, 4000);
  }

  /* ---------- Menu móvel ---------- */
  const menu = $('#menu-toggle'), nav = $('#mobile-nav');
  if (menu && nav) {
    menu.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      menu.setAttribute('aria-expanded', String(open));
    });
  }

  /* ---------- Lista de orçamento ---------- */
  let cart = [];
  try {
    const saved = JSON.parse(localStorage.getItem(KEY) || '[]');
    if (Array.isArray(saved)) {
      cart = saved
        .filter(x => x && find(x.id) && Number.isInteger(x.qty) && x.qty > 0 && x.qty <= 999)
        .map(x => ({ id: x.id, qty: x.qty }));
    }
  } catch (e) { /* armazenamento indisponível */ }

  const dialog = $('#quote-dialog');
  const review = $('#review');

  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(cart)); }
    catch (e) { notify('Armazenamento local indisponível. A lista funcionará nesta sessão.'); }
    render();
    if (review) review.hidden = true;
  }

  function render() {
    const total = cart.reduce((s, x) => s + x.qty, 0);
    all('.count').forEach(el => { el.textContent = total; });
    const holder = $('#cart-items');
    if (!holder) return;
    holder.innerHTML = cart.length
      ? cart.map(x => {
          const p = find(x.id);
          const img = p.imagem || p.ilustracao;
          return `<div class="cart-item">${img ? `<img src="${esc(ROOT + img)}" alt="">` : ''}<div><b>${esc(p.nome)}</b><p class="help">Ref. ${esc(p.referencia)} · ${esc(p.unidade)}</p><button class="remove" type="button" data-remove="${esc(p.id)}">Remover</button></div><label><span class="help">Quantidade</span><br><input type="number" min="1" max="999" step="1" value="${x.qty}" data-qty="${esc(p.id)}" aria-label="Quantidade de ${esc(p.nome)}"></label></div>`;
        }).join('')
      : '<p class="empty">Sua lista está vazia. Adicione itens do catálogo ou descreva sua necessidade nas observações.</p>';
  }

  function add(id, qty = 1) {
    if (!find(id)) return;
    const item = cart.find(x => x.id === id);
    if (item) item.qty = Math.min(999, item.qty + qty);
    else cart.push({ id, qty });
    save();
    notify('Item adicionado ao orçamento.');
  }

  function openQuote(mode, focusNotes) {
    if (!dialog) return;
    if (mode) $('#mode').value = mode;
    $('#delivery-fields').hidden = $('#mode').value !== 'Entrega';
    dialog.showModal();
    if (focusNotes) $('#notes').focus();
  }

  document.addEventListener('click', e => {
    const opener = e.target.closest('[data-cart]');
    if (opener) { openQuote(opener.dataset.mode, 'focusNotes' in opener.dataset); return; }

    const addBtn = e.target.closest('[data-add]');
    if (addBtn) {
      let qty = 1;
      if (addBtn.dataset.qtyFrom) {
        const input = $(addBtn.dataset.qtyFrom);
        qty = Number(input.value);
        if (!input.reportValidity() || !Number.isInteger(qty)) return;
      }
      add(addBtn.dataset.add, qty);
      return;
    }

    const remove = e.target.closest('[data-remove]');
    if (remove) { cart = cart.filter(x => x.id !== remove.dataset.remove); save(); $('#quote-title').focus(); return; }

    const close = e.target.closest('[data-close]');
    if (close) close.closest('dialog').close();
  });

  if (dialog) {
    $('#cart-items').addEventListener('change', e => {
      if (!e.target.matches('[data-qty]')) return;
      const qty = Number(e.target.value);
      if (!Number.isInteger(qty) || qty < 1 || qty > 999) { e.target.reportValidity(); render(); return; }
      cart.find(x => x.id === e.target.dataset.qty).qty = qty;
      save();
    });
    $('#clear-cart').addEventListener('click', () => {
      cart = []; save();
      try { localStorage.removeItem(KEY); } catch (e) {}
      notify('Lista de itens removida.');
    });
    $('#mode').addEventListener('change', () => {
      $('#delivery-fields').hidden = $('#mode').value !== 'Entrega';
      review.hidden = true;
    });
    $('#quote-form').addEventListener('input', () => { review.hidden = true; });

    let prepared = '';
    $('#quote-form').addEventListener('submit', e => {
      e.preventDefault();
      const notes = $('#notes').value.trim();
      if (!cart.length && !notes) { notify('Adicione um item ou descreva sua necessidade nas observações.'); return; }
      const delivery = $('#mode').value === 'Entrega';
      const place = [$('#city').value.trim(), $('#cep').value.trim()].filter(Boolean).join(' / ');
      const lines = cart.length
        ? cart.map(x => { const p = find(x.id); return `- ${p.nome} (Ref. ${p.referencia}) — ${x.qty} ${p.unidade}(s)`; }).join('\n')
        : '- Lista descrita nas observações.';
      prepared = `Olá! Gostaria de solicitar um orçamento à ${config.marca || 'Norte E.P.I.S'}.\n\n`
        + (config.modoDemonstracao ? '(Mensagem gerada na versão de demonstração do site.)\n\n' : '')
        + `Produtos:\n${lines}\n\nRecebimento: ${$('#mode').value}`
        + (delivery && place ? `\nCidade/CEP: ${place}` : '')
        + (notes ? `\nObservações: ${notes}` : '')
        + '\n\nPoderiam confirmar disponibilidade, valores, tamanhos e CA?';
      $('#message').value = prepared;
      review.hidden = false;
      $('#send-wa').disabled = !waOk();
      $('#wa-note').textContent = waOk()
        ? 'Revise a mensagem. Abrir o WhatsApp não confirma compra.'
        : 'WhatsApp não configurado em dados/site.json. Copie a mensagem para enviar.';
      review.scrollIntoView({ block: 'nearest' });
    });
    $('#send-wa').addEventListener('click', () => {
      if (!waOk() || !prepared) return;
      window.open('https://wa.me/' + config.whatsapp + '?text=' + encodeURIComponent(prepared), '_blank', 'noopener,noreferrer');
    });
    $('#copy-message').addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(prepared); notify('Mensagem copiada.'); }
      catch (e) { $('#message').focus(); $('#message').select(); notify('Selecione e copie o texto da mensagem.'); }
    });
  }

  /* ---------- Catálogo (produtos.html): busca, categoria e ordenação ---------- */
  const grid = $('#product-grid');
  if (grid) {
    const query = $('#query'), sort = $('#sort');
    const cards = all('[data-product]', grid);
    const currentCat = () => (all('[data-cat-radio]').find(r => r.checked && r.offsetParent !== null) || {}).value || '';
    const filter = () => {
      const q = clean(query.value.trim()), cat = currentCat();
      let n = 0;
      cards.forEach(el => {
        const p = find(el.dataset.product);
        const show = (!cat || p.categoria === cat) && clean([p.nome, p.categoria, p.marca, p.referencia, p.material || ''].join(' ')).includes(q);
        el.hidden = !show;
        if (show) n++;
      });
      $('#no-results').hidden = n > 0;
      $('#result-count').textContent = n === 1 ? '1 produto' : `${n} produtos`;
    };
    const order = () => {
      const mode = sort.value;
      const key = el => find(el.dataset.product);
      const sorted = mode === 'cat' ? cards.slice() : cards.slice().sort((a, b) => {
        const pa = key(a), pb = key(b);
        if (mode === 'ref') return pa.referencia.localeCompare(pb.referencia);
        const c = pa.nome.localeCompare(pb.nome, 'pt-BR');
        return mode === 'za' ? -c : c;
      });
      sorted.forEach(el => grid.appendChild(el));
    };
    // sincroniza os dois grupos de categoria (lateral no computador, chips no celular)
    document.addEventListener('change', e => {
      if (!e.target.matches('[data-cat-radio]')) return;
      all(`[data-cat-radio][value="${CSS.escape(e.target.value)}"]`).forEach(r => { r.checked = true; });
      filter();
    });
    query.addEventListener('input', filter);
    sort.addEventListener('change', order);
    const busca = new URLSearchParams(location.search).get('busca');
    if (busca) { query.value = busca; $('#header-query').value = busca; filter(); }
  }

  /* ---------- Quantidade com + e − (página do produto) ---------- */
  all('[data-step]').forEach(b => b.addEventListener('click', () => {
    const input = $('#qty');
    const v = Math.min(999, Math.max(1, (Number(input.value) || 1) + Number(b.dataset.step)));
    input.value = v;
  }));

  /* ---------- Vitrines com rolagem lateral ---------- */
  all('[data-shelf]').forEach(b => b.addEventListener('click', () => {
    const track = b.parentElement.querySelector('.shelf-track');
    track.scrollBy({ left: Number(b.dataset.shelf) * track.clientWidth * 0.9 });
  }));

  /* ---------- Banner rotativo ---------- */
  const slides = $('#slides');
  if (slides) {
    const items = all('.slide', slides), dots = all('#dots button');
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    let index = 0, auto;
    const go = i => { index = (i + items.length) % items.length; slides.scrollTo({ left: items[index].offsetLeft - slides.offsetLeft }); };
    const mark = () => {
      index = Math.round(slides.scrollLeft / slides.clientWidth);
      dots.forEach((d, i) => d.setAttribute('aria-current', String(i === index)));
    };
    slides.addEventListener('scroll', () => { clearTimeout(slides._t); slides._t = setTimeout(mark, 80); });
    dots.forEach((d, i) => d.addEventListener('click', () => { go(i); restart(); }));
    all('[data-slide]').forEach(b => b.addEventListener('click', () => { go(index + Number(b.dataset.slide)); restart(); }));
    slides.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') { go(index + 1); restart(); }
      if (e.key === 'ArrowLeft') { go(index - 1); restart(); }
    });
    const restart = () => { clearInterval(auto); if (!reduce) auto = setInterval(() => go(index + 1), 6500); };
    ['mouseenter', 'focusin', 'touchstart'].forEach(ev => slides.parentElement.addEventListener(ev, () => clearInterval(auto), { passive: true }));
    slides.parentElement.addEventListener('mouseleave', restart);
    restart();
  }

  /* ---------- Compatibilidade com links antigos (0.2.0) ---------- */
  const params = new URLSearchParams(location.search);
  const oldItem = params.get('item');
  if (oldItem && find(oldItem)) location.replace(`produtos/${encodeURIComponent(oldItem)}.html`);
  const oldCat = params.get('categoria');
  if (oldCat && /^[a-z-]+$/.test(oldCat) && !grid) location.replace(`produtos/${oldCat}.html`);
  if (params.get('orcamento')) openQuote();

  render();
})();
