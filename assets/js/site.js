/* Conlee Mechanical — site interactions. No dependencies. */
{
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const store = {
  get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
};
const safe = (name, fn) => { try { fn(); } catch (e) { console.warn('[' + name + ']', e); } };
const toast = (msg) => {
  let t = $('.toast');
  if (!t) { t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role', 'status'); document.body.appendChild(t); }
  t.innerHTML = '<svg class="ico" aria-hidden="true"><use href="#i-check"/></svg><span></span>';
  t.querySelector('span').textContent = msg;
  t.classList.add('show'); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('show'), 2600);
};

/* ---------- Demo notice ---------- */
safe('demo', () => {
  const d = $('[data-demo]'); if (!d) return;
  if (store.get('cm-demo-x') === '1') d.remove();
  $('[data-demo-x]', d)?.addEventListener('click', () => { d.remove(); store.set('cm-demo-x', '1'); });
});

/* ---------- Header ---------- */
const hdr = $('[data-hdr]');
safe('header', () => {
  if (!hdr) return;
  const upd = () => hdr.classList.toggle('solid', scrollY > 24 || !!$('.mega.open'));
  addEventListener('scroll', upd, { passive: true }); upd();
  hdr._upd = upd;
});

/* ---------- Mega menus ---------- */
safe('mega', () => {
  const btns = $$('[data-mega]');
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const close = (except) => btns.forEach(b => { if (b === except) return; b.setAttribute('aria-expanded', 'false'); $('#' + b.getAttribute('aria-controls'))?.classList.remove('open'); });
  const open = (b) => { close(b); b.setAttribute('aria-expanded', 'true'); $('#' + b.getAttribute('aria-controls'))?.classList.add('open'); hdr?._upd?.(); };
  btns.forEach(b => {
    const m = $('#' + b.getAttribute('aria-controls')); let t;
    b.addEventListener('click', () => { b.getAttribute('aria-expanded') === 'true' ? (close(), hdr?._upd?.()) : open(b); });
    if (fine) {
      const li = b.closest('li');
      li.addEventListener('mouseenter', () => { clearTimeout(t); t = setTimeout(() => open(b), 90); });
      li.addEventListener('mouseleave', () => { clearTimeout(t); t = setTimeout(() => { close(); hdr?._upd?.(); }, 160); });
    }
    m?.addEventListener('keydown', e => { if (e.key === 'Escape') { close(); b.focus(); hdr?._upd?.(); } });
  });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') { close(); hdr?._upd?.(); } });
  document.addEventListener('click', e => { if (!e.target.closest('.nav')) { close(); hdr?._upd?.(); } });
});

/* ---------- Mobile nav ---------- */
safe('mnav', () => {
  const nav = $('#mnav'), burger = $('[data-burger]'); if (!nav || !burger) return;
  const set = (o) => { nav.hidden = !o; burger.setAttribute('aria-expanded', String(o)); document.body.style.overflow = o ? 'hidden' : ''; if (o) $('a,button', nav)?.focus(); else burger.focus(); };
  burger.addEventListener('click', () => set(true));
  $('[data-mnav-x]', nav)?.addEventListener('click', () => set(false));
  nav.addEventListener('keydown', e => { if (e.key === 'Escape') set(false); });
});

/* ---------- Hero reel ---------- */
safe('reel', () => {
  const hero = $('[data-reel]'); if (!hero) return;
  const scenes = $$('.reel-s', hero), btns = $$('.reel-b', hero), cap = $('.reel-cap', hero), pp = $('[data-pp]', hero);
  let i = 0, timer = 0, start = 0, remain = 0, paused = reduced, userPaused = false;
  const dur = (n) => (+scenes[n].dataset.dur || 8) * 1000;
  const restart = (el, cls) => { el.classList.remove(cls); void el.offsetWidth; el.classList.add(cls); };
  const show = (n, first) => {
    const prev = scenes[i];
    if (!first && prev !== scenes[n]) { prev.classList.remove('on'); prev.classList.add('off'); setTimeout(() => { if (!prev.classList.contains('on')) prev.classList.remove('off'); }, 1900); }
    i = n; const s = scenes[i]; s.classList.remove('off'); restart(s, 'on');
    hero.style.setProperty('--dur', dur(i) / 1000 + 's');
    btns.forEach((b, k) => { b.classList.toggle('done', k < i); b.classList.remove('on'); b.setAttribute('aria-current', k === i ? 'true' : 'false'); });
    restart(btns[i], 'on');
    if (cap) { cap.querySelector('strong').textContent = s.dataset.title; cap.querySelector('span').textContent = s.dataset.cap; }
    clearTimeout(timer); remain = dur(i); if (!paused) run();
  };
  const run = () => { start = performance.now(); clearTimeout(timer); timer = setTimeout(() => show((i + 1) % scenes.length), remain); };
  const pause = () => { if (paused) return; paused = true; clearTimeout(timer); remain -= performance.now() - start; hero.classList.add('paused'); pp?.setAttribute('aria-label', 'Play background reel'); };
  const play = () => { if (!paused) return; paused = false; hero.classList.remove('paused'); pp?.setAttribute('aria-label', 'Pause background reel'); run(); };
  btns.forEach((b, k) => b.addEventListener('click', () => { show(k); }));
  pp?.addEventListener('click', () => { if (paused) { userPaused = false; play(); } else { userPaused = true; pause(); } });
  if (reduced) { hero.classList.add('paused'); pp?.setAttribute('aria-label', 'Play background reel'); }
  show(0, true);
  if (reduced) { remain = dur(0); }
  const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) pause(); else if (!userPaused && !reduced) play(); }), { threshold: .15 });
  io.observe(hero);
  document.addEventListener('visibilitychange', () => { if (document.hidden) pause(); else if (!userPaused && !reduced) play(); });
});

/* ---------- Counters + reveal ---------- */
safe('reveal', () => {
  const fmt = (v, d) => v.toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
  const count = (el) => {
    const to = parseFloat(el.dataset.count), d = +(el.dataset.dec || 0);
    if (reduced) { el.textContent = fmt(to, d); return; }
    const t0 = performance.now(), T = 1400;
    const step = (t) => { const p = Math.min(1, (t - t0) / T), e = 1 - Math.pow(1 - p, 3); el.textContent = fmt(to * e, d); if (p < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('in'); $$('[data-count]', e.target).forEach(count);
    if (e.target.matches('[data-count]')) count(e.target);
    io.unobserve(e.target);
  }), { threshold: .14, rootMargin: '0px 0px -40px 0px' });
  $$('.rv, [data-count-group]').forEach(el => io.observe(el));
});

/* ---------- Generic tabs (role=tablist) ---------- */
safe('tabs', () => {
  $$('[role=tablist]').forEach(list => {
    const tabs = $$('[role=tab]', list);
    const sel = (t, focus) => {
      tabs.forEach(x => { const on = x === t; x.setAttribute('aria-selected', String(on)); x.tabIndex = on ? 0 : -1; const p = $('#' + x.getAttribute('aria-controls')); if (p) p.hidden = !on; });
      if (focus) t.focus();
      list.dispatchEvent(new CustomEvent('tabchange', { detail: t }));
    };
    tabs.forEach((t, k) => {
      t.addEventListener('click', () => { sel(t); list._user = true; });
      t.addEventListener('keydown', e => {
        const h = list.getAttribute('aria-orientation') === 'vertical';
        const nxt = { ArrowRight: 1, ArrowLeft: -1, ArrowDown: h ? 1 : 0, ArrowUp: h ? -1 : 0 }[e.key];
        if (nxt) { e.preventDefault(); sel(tabs[(k + nxt + tabs.length) % tabs.length], true); list._user = true; }
        if (e.key === 'Home') { e.preventDefault(); sel(tabs[0], true); }
        if (e.key === 'End') { e.preventDefault(); sel(tabs[tabs.length - 1], true); }
      });
    });
    list._sel = sel;
    const hashTab = location.hash && tabs.find(t => t.dataset.hash === location.hash.slice(1));
    if (hashTab) sel(hashTab);
  });
});

/* ---------- Lifecycle wheel ---------- */
safe('life', () => {
  const root = $('[data-life]'); if (!root) return;
  const list = $('[role=tablist]', root), tabs = $$('[role=tab]', list);
  const paint = (k) => {
    $$('.lv-arc,.lv-node,.lv-lbl,.lv-head', root).forEach(el => el.classList.toggle('on', +el.dataset.i === k));
  };
  list.addEventListener('tabchange', e => paint(tabs.indexOf(e.detail)));
  paint(0);
  if (reduced) return;
  let k = 0, h;
  const io = new IntersectionObserver(es => es.forEach(e => {
    clearInterval(h);
    if (e.isIntersecting) h = setInterval(() => { if (list._user) return clearInterval(h); k = (k + 1) % tabs.length; list._sel(tabs[k]); }, 5200);
  }), { threshold: .4 });
  io.observe(root);
});

/* ---------- Building section explorer ---------- */
safe('bsection', () => {
  const root = $('[data-bs]'); if (!root) return;
  const fig = $('.bs-fig', root), btns = $$('.bs-btn', root), info = $('.bs-info', root);
  const sel = (key) => {
    const same = fig.dataset.sys === key;
    key = same ? '' : key; fig.dataset.sys = key;
    fig.classList.toggle('focus', !!key);
    $$('.sys', fig).forEach(g => g.classList.toggle('on', !!key && g.dataset.sys.split(' ').includes(key)));
    $$('.hs', fig).forEach(h => h.classList.toggle('on', h.dataset.sys === key));
    btns.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.sys === key)));
    const tpl = $('template[data-info="' + (key || 'intro') + '"]', root);
    if (tpl) { info.innerHTML = ''; info.appendChild(tpl.content.cloneNode(true)); }
  };
  btns.forEach(b => b.addEventListener('click', () => sel(b.dataset.sys)));
  $$('.hs', fig).forEach(h => {
    h.addEventListener('click', () => sel(h.dataset.sys));
    h.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); sel(h.dataset.sys); } });
  });
  sel('');
});

/* ---------- Projects: filter + modal ---------- */
safe('projects', () => {
  const dataEl = $('#pj-data'); const data = dataEl ? JSON.parse(dataEl.textContent) : {};
  const grid = $('[data-pj-grid]');
  if (grid) {
    const chips = $$('[data-filter]'), cards = $$('.pj', grid), empty = $('[data-empty]');
    const apply = (f, push) => {
      let n = 0;
      cards.forEach(c => { const show = f === 'all' || c.dataset.cat.split(' ').includes(f); c.classList.toggle('hide', !show); if (show) n++; });
      chips.forEach(ch => ch.setAttribute('aria-pressed', String(ch.dataset.filter === f)));
      if (empty) empty.hidden = n > 0;
      if (push) history.replaceState(null, '', f === 'all' ? location.pathname : '#' + f);
    };
    chips.forEach(ch => {
      const f = ch.dataset.filter, n = f === 'all' ? cards.length : cards.filter(c => c.dataset.cat.split(' ').includes(f)).length;
      const s = ch.querySelector('.n'); if (s) s.textContent = n;
      ch.addEventListener('click', () => apply(f, true));
    });
    const h = location.hash.slice(1); apply(chips.some(c => c.dataset.filter === h) ? h : 'all');
    addEventListener('hashchange', () => { const h2 = location.hash.slice(1); if (chips.some(c => c.dataset.filter === h2)) apply(h2); });
  }
  const dlg = $('#pj-modal'); if (!dlg) return;
  const esc = (s) => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const root = dlg.dataset.root || '';
  let opener = null;
  const open = (id) => {
    const p = data[id]; if (!p) return;
    $('[data-m-img]', dlg).innerHTML = '<img src="' + esc(root + 'assets/img/' + p.img + '.webp') + '" alt="' + esc(p.alt) + '">';
    $('[data-m-tag]', dlg).textContent = p.market + ' · ' + p.loc;
    $('[data-m-title]', dlg).textContent = p.title;
    $('[data-m-body]', dlg).innerHTML = p.body.map(t => '<p>' + esc(t) + '</p>').join('');
    $('[data-m-scope]', dlg).innerHTML = p.scope.map(t => '<li><svg class="ico" aria-hidden="true"><use href="#i-check"/></svg><span>' + esc(t) + '</span></li>').join('');
    $('[data-m-facts]', dlg).innerHTML = p.facts.map(f => '<div><dt>' + esc(f[0]) + '</dt><dd>' + esc(f[1]) + '</dd></div>').join('');
    if (typeof dlg.showModal === 'function') dlg.showModal(); else dlg.setAttribute('open', '');
    document.body.style.overflow = 'hidden';
  };
  $$('[data-pj]').forEach(b => b.addEventListener('click', () => { opener = b; open(b.dataset.pj); }));
  const close = () => { dlg.close ? dlg.close() : dlg.removeAttribute('open'); };
  $('[data-m-x]', dlg).addEventListener('click', close);
  dlg.addEventListener('click', e => { if (e.target === dlg) close(); });
  dlg.addEventListener('close', () => { document.body.style.overflow = ''; opener?.focus(); });
});

/* ---------- Forms ---------- */
safe('forms', () => {
  const ref = (p) => p + '-' + new Date().getFullYear().toString().slice(2) + '-' + String(Math.floor(Math.random() * 90000) + 10000);
  const check = (scope) => {
    let ok = true, first = null;
    $$('[required]', scope).forEach(inp => {
      const f = inp.closest('.field') || inp.closest('.opts')?.parentElement; if (!f) return;
      let bad;
      if (inp.type === 'radio') bad = !$$('input[name="' + inp.name + '"]', scope).some(r => r.checked);
      else if (inp.type === 'email') bad = !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(inp.value.trim());
      else if (inp.type === 'tel') bad = inp.value.replace(/\D/g, '').length < 10;
      else bad = !inp.value.trim();
      f.classList.toggle('bad', bad); if (bad) { ok = false; first = first || inp; }
    });
    if (first) first.focus();
    return ok;
  };
  $$('form[data-form]').forEach(form => {
    const steps = $$('.fs', form), prog = $$('.prog i', form), lbl = $('[data-step-lbl]', form);
    let s = 0;
    const go = (n) => {
      s = n; steps.forEach((f, k) => f.hidden = k !== s); prog.forEach((p, k) => p.classList.toggle('on', k <= s));
      if (lbl) lbl.textContent = 'Step ' + (s + 1) + ' of ' + steps.length + ' · ' + steps[s].dataset.title;
      $('[data-back]', form)?.toggleAttribute('hidden', s === 0);
      $('[data-next]', form)?.toggleAttribute('hidden', s === steps.length - 1);
      $('[data-submit]', form)?.toggleAttribute('hidden', s !== steps.length - 1 && steps.length > 1);
    };
    if (steps.length) go(0);
    $('[data-next]', form)?.addEventListener('click', () => { if (check(steps[s])) { go(s + 1); form.scrollIntoView({ block: 'start' }); } });
    $('[data-back]', form)?.addEventListener('click', () => go(s - 1));
    form.addEventListener('input', e => e.target.closest('.field')?.classList.remove('bad'));
    form.addEventListener('change', e => {
      if (e.target.name === 'priority') { const em = $('[data-em]', form); if (em) em.hidden = e.target.value !== 'emergency'; }
      e.target.closest('.field, .opts')?.parentElement?.classList.remove('bad');
    });
    form.addEventListener('submit', e => {
      e.preventDefault();
      if (!check(steps.length ? steps[s] : form)) return;
      const ok = $('[data-ok]', form.parentElement);
      const r = $('.ref', ok); if (r) r.textContent = ref(form.dataset.form);
      form.hidden = true; ok.hidden = false; ok.scrollIntoView({ block: 'center' }); ok.focus();
    });
    $$('.drop', form).forEach(d => {
      const inp = $('input[type=file]', d), list = d.parentElement.querySelector('.files');
      const show = () => { list.innerHTML = ''; Array.from(inp.files).forEach(f => { const li = document.createElement('li'); const a = document.createElement('span'); a.textContent = f.name; const b = document.createElement('span'); b.className = 'muted'; b.textContent = (f.size / 1048576).toFixed(1) + ' MB'; li.append(a, b); list.appendChild(li); }); };
      inp.addEventListener('change', show);
      ['dragenter', 'dragover'].forEach(t => d.addEventListener(t, () => d.classList.add('over')));
      ['dragleave', 'drop'].forEach(t => d.addEventListener(t, () => d.classList.remove('over')));
    });
  });
  $$('[data-reset]').forEach(b => b.addEventListener('click', () => {
    const ok = b.closest('[data-ok]'), form = ok.parentElement.querySelector('form');
    form.reset(); form.hidden = false; ok.hidden = true; $$('.files', form).forEach(l => l.innerHTML = '');
    const st = $$('.fs', form); if (st.length) { st.forEach((f, k) => f.hidden = k !== 0); $$('.prog i', form).forEach((p, k) => p.classList.toggle('on', k === 0)); $('[data-back]', form)?.setAttribute('hidden', ''); $('[data-next]', form)?.removeAttribute('hidden'); $('[data-submit]', form)?.setAttribute('hidden', ''); const l = $('[data-step-lbl]', form); if (l) l.textContent = 'Step 1 of ' + st.length + ' · ' + st[0].dataset.title; }
  }));
});

/* ---------- Prequal packet builder ---------- */
safe('prequal', () => {
  const root = $('[data-packet]'); if (!root) return;
  const boxes = $$('input[type=checkbox]', root), out = $('[data-packet-out]'), cnt = $('[data-packet-n]');
  const upd = () => { const n = boxes.filter(b => b.checked).length; if (cnt) cnt.textContent = n + (n === 1 ? ' document' : ' documents'); };
  boxes.forEach(b => b.addEventListener('change', upd)); upd();
  $('[data-copy-packet]')?.addEventListener('click', async () => {
    const items = boxes.filter(b => b.checked).map(b => '• ' + b.dataset.doc);
    const txt = 'Prequalification request — Conlee Mechanical\n\nPlease send the following:\n' + (items.join('\n') || '• (none selected)') + '\n\nProject: \nBid date: \nRequested by: ';
    if (out) out.textContent = txt;
    try { await navigator.clipboard.writeText(txt); toast('Request copied: paste it into an email to prequal@conleemechanical.example'); }
    catch (e) { toast('Copy was blocked. Select the text below and copy it.'); }
  });
  $('[data-all]', root)?.addEventListener('click', () => { const all = boxes.every(b => b.checked); boxes.forEach(b => b.checked = !all); upd(); });
});

/* ---------- Copy buttons ---------- */
safe('copy', () => {
  $$('[data-copy]').forEach(b => b.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(b.dataset.copy); toast('Copied ' + b.dataset.copy); } catch (e) { toast('Copy was blocked: ' + b.dataset.copy); }
  }));
});

/* ---------- Sub-navigation highlight ---------- */
safe('subnav', () => {
  const sn = $('.subnav'); if (!sn) return;
  const links = $$('a[href^="#"]', sn), map = new Map();
  links.forEach(a => { const t = $(a.getAttribute('href')); if (t) map.set(t, a); });
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { links.forEach(l => l.classList.remove('on')); const a = map.get(e.target); a?.classList.add('on'); const w = sn.querySelector('.wrap'); if (a && w) w.scrollTo({ left: a.offsetLeft - 24, behavior: reduced ? 'auto' : 'smooth' }); }
  }), { rootMargin: '-45% 0px -50% 0px' });
  map.forEach((_, t) => io.observe(t));
});

safe('year', () => $$('[data-year]').forEach(y => y.textContent = new Date().getFullYear()));
}
