(function () {
  'use strict';
  var D = JSON.parse(document.getElementById('dades').textContent);
  var L = D['lliçons'], M = D.moduls, ORDRE = D.ordre;
  var KEY = 'curset-claude-papa-v1';
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var main = $('#principal'), menu = $('#menu');

  // ------------------------------------------------------------ estat (localStorage)
  var st = carrega();
  function carrega() {
    var def = { done: {}, quiz: {}, last: null, font: 1, contrast: false };
    try { var s = JSON.parse(localStorage.getItem(KEY) || '{}'); for (var k in s) def[k] = s[k]; } catch (e) {}
    return def;
  }
  function desa() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
  var potDesar = (function () { try { localStorage.setItem(KEY + '-t', '1'); localStorage.removeItem(KEY + '-t'); return true; } catch (e) { return false; } })();

  function esc(t) { return String(t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function norm(t) { return String(t).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }
  function fets(ids) { return ids.filter(function (id) { return st.done[id]; }).length; }
  function pct(a, b) { return b ? Math.round(100 * a / b) : 0; }
  function minuts(n) { return n ? (n >= 60 ? Math.floor(n / 60) + ' h ' + (n % 60 ? n % 60 + ' min' : '') : n + ' min') : ''; }
  function numMod(id) { return 'Mòdul ' + parseInt(id.slice(1), 10); }
  function blocDe(mid) { for (var i = 0; i < D.blocs.length; i++) if (D.blocs[i].moduls.indexOf(mid) >= 0) return D.blocs[i]; return null; }

  function toast(msg) {
    var t = $('#toast'); t.textContent = msg; t.hidden = false;
    clearTimeout(toast.t); toast.t = setTimeout(function () { t.hidden = true; }, 2600);
  }

  // ------------------------------------------------------------ preferències visuals
  function aplicaVisual() {
    document.documentElement.className = 'f' + st.font + (st.contrast ? ' contrast' : '');
    $('#btn-contrast').setAttribute('aria-pressed', st.contrast ? 'true' : 'false');
  }
  $('#btn-mes').onclick = function () { if (st.font < 3) { st.font++; desa(); aplicaVisual(); } else toast('Ja és la lletra més gran'); };
  $('#btn-menys').onclick = function () { if (st.font > 0) { st.font--; desa(); aplicaVisual(); } else toast('Ja és la lletra més petita'); };
  $('#btn-contrast').onclick = function () { st.contrast = !st.contrast; desa(); aplicaVisual(); };
  aplicaVisual();

  // ------------------------------------------------------------ menú lateral
  function obreMenu(obrir) {
    menu.classList.toggle('obert', obrir);
    $('#vel').hidden = !obrir;
    $('#btn-menu').setAttribute('aria-expanded', obrir ? 'true' : 'false');
  }
  $('#btn-menu').onclick = function () { obreMenu(!menu.classList.contains('obert')); };
  $('#btn-menu-flot').onclick = function () { obreMenu(true); };
  $('#vel').onclick = function () { obreMenu(false); };
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') obreMenu(false); });

  function pintaMenu(ruta) {
    var h = '<a href="#/" class="menu-inici' + (ruta.tipus === 'inici' ? ' actiu' : '') + '">🏠 Inici</a>';
    var modActual = ruta.tipus === 'l' && L[ruta.id] ? L[ruta.id].modul : (ruta.tipus === 'm' ? ruta.id : null);
    D.blocs.forEach(function (b) {
      if (!b.moduls.length) return;
      h += '<div class="menu-bloc">Bloc ' + b.num + ' · ' + esc(b.titol) + '</div>';
      b.moduls.forEach(function (mid) {
        var m = M[mid], n = fets(m['lliçons']), tot = m['lliçons'].length;
        h += '<details' + (mid === modActual ? ' open' : '') + '><summary><span>' + esc(numMod(mid).replace('Mòdul ', 'M')) + '. ' + esc(m.titol) + '</span>'
          + '<span class="compte-mod' + (tot && n === tot ? ' complet' : '') + '">' + (tot && n === tot ? '✓ ' : '') + n + '/' + tot + '</span></summary><ul>'
          + '<li><a class="mod-link' + (ruta.tipus === 'm' && ruta.id === mid ? ' actiu' : '') + '" href="#/m/' + mid + '">Presentació del mòdul</a></li>';
        m['lliçons'].forEach(function (lid) {
          var l = L[lid];
          h += '<li class="' + (st.done[lid] ? 'fet' : '') + '"><a href="#/l/' + lid + '"' + (ruta.id === lid ? ' class="actiu" aria-current="page"' : '') + '><span class="check"></span><span>' + esc(l.titol) + '</span></a></li>';
        });
        h += '</ul></details>';
      });
    });
    if (D.extres.length || D.fitxersExtres.length) {
      h += '<div class="menu-bloc menu-extres">Extres</div><ul style="padding-left:0">';
      D.extres.forEach(function (x) { h += '<li><a href="#/x/' + x.id + '"' + (ruta.tipus === 'x' && ruta.id === x.id ? ' class="actiu"' : '') + '>📄 ' + esc(x.titol) + '</a></li>'; });
      D.fitxersExtres.forEach(function (f) { h += '<li><a href="' + f.href + '" target="_blank" rel="noopener">📎 ' + esc(f.name) + '</a></li>'; });
      h += '</ul>';
    }
    h += '<div class="menu-peu">Actualitzat: ' + esc(D.generat) + (potDesar ? '' : '<br>⚠️ Aquest navegador no desa el progrés.') + '</div>';
    menu.innerHTML = h;
    $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { obreMenu(false); }); });
  }

  function pintaProgres() {
    var p = pct(fets(ORDRE), ORDRE.length);
    $('#barra-global').style.width = p + '%';
    $('#pct-global').textContent = p + '% fet';
  }

  // ------------------------------------------------------------ pàgines
  function seguentPendent() { for (var i = 0; i < ORDRE.length; i++) if (!st.done[ORDRE[i]]) return ORDRE[i]; return null; }

  function avisMostra() {
    return D.teMostra ? '<div class="avis-mostra">🧪 Aquesta web inclou <strong>lliçons de mostra</strong> mentre s\'escriu el contingut definitiu.</div>' : '';
  }

  function pInici() {
    var n = fets(ORDRE), tot = ORDRE.length, p = pct(n, tot);
    var seg = seguentPendent(), ultim = st.last && L[st.last] ? st.last : null;
    var boto = '';
    if (!tot) boto = '<p>Encara no hi ha lliçons. Torna-hi aviat!</p>';
    else if (!n && seg) boto = '<a class="btn-primari" href="#/l/' + seg + '">▶ Comença la primera lliçó</a>';
    else if (seg) boto = '<a class="btn-primari" href="#/l/' + (ultim && !st.done[ultim] ? ultim : seg) + '">▶ Continua on ho vas deixar</a>';
    else boto = '<p><strong>🎉 Has acabat tot el curs! Enhorabona!</strong></p>';
    var h = avisMostra() + '<section class="hero"><h1>Hola! Aprenem a fer servir Claude 👋</h1>'
      + '<p>Un curs pas a pas, pensat per a la teva feina: mails, Excels, presentacions, visites a clients i molt més. Uns 30 minuts al dia.</p>'
      + '<div class="gran-progres"><div class="barra"><div class="barra-ple" style="width:' + p + '%"></div></div><span>' + n + ' de ' + tot + ' lliçons</span></div>'
      + boto + '</section>'
      + '<h2>Com funciona</h2><ul class="passos">'
      + '<li><strong>1. Llegeix</strong>Cada lliçó és curta: 10–20 minuts.</li>'
      + '<li><strong>2. Copia i prova</strong>Clica <em>Copiar</em> als requadres foscos i enganxa-ho a Claude.</li>'
      + '<li><strong>3. Comprova</strong>Respon el mini-test del final.</li>'
      + '<li><strong>4. Marca-ho com a fet</strong>El teu progrés es desa en aquest ordinador.</li></ul>';
    D.blocs.forEach(function (b) {
      if (!b.moduls.length) return;
      h += '<div class="bloc-titol-gran"><h2>Bloc ' + b.num + ' · ' + esc(b.titol) + '</h2></div><div class="targetes">';
      b.moduls.forEach(function (mid) { h += targetaModul(mid); });
      h += '</div>';
    });
    if (D.extres.length) {
      h += '<div class="bloc-titol-gran"><h2>Extres</h2></div><div class="targetes">';
      D.extres.forEach(function (x) { h += '<a class="targeta" href="#/x/' + x.id + '"><span class="num">EXTRA</span><span class="tit">' + esc(x.titol) + '</span></a>'; });
      h += '</div>';
    }
    return h;
  }

  function targetaModul(mid) {
    var m = M[mid], n = fets(m['lliçons']), tot = m['lliçons'].length;
    return '<a class="targeta' + (tot ? '' : ' buida') + '" href="#/m/' + mid + '"><span class="num">' + esc(numMod(mid).toUpperCase()) + '</span>'
      + '<span class="tit">' + esc(m.titol) + '</span>'
      + '<span class="info">' + tot + ' lliçons' + (m.durada ? ' · ' + minuts(m.durada) : '') + (tot && n === tot ? ' · ✓ fet' : '') + '</span>'
      + '<div class="barra"><div class="barra-ple" style="width:' + pct(n, tot) + '%"></div></div></a>';
  }

  function pModul(mid) {
    var m = M[mid]; if (!m) return null;
    var b = blocDe(mid), n = fets(m['lliçons']);
    var h = '<div class="molla"><a href="#/">Inici</a> › Bloc ' + (b ? b.num + ' · ' + esc(b.titol) : '') + '</div>'
      + '<h1>' + esc(numMod(mid)) + '. ' + esc(m.titol) + '</h1><div class="xips">'
      + (m.durada ? '<span class="xip">⏱ ' + minuts(m.durada) + '</span>' : '')
      + '<span class="xip' + (n && n === m['lliçons'].length ? ' fet' : '') + '">✓ ' + n + ' de ' + m['lliçons'].length + ' fetes</span>'
      + (m.mostra ? '<span class="xip mostra">Mostra</span>' : '') + '</div>';
    if (m.objectius.length) h += '<div class="caixa"><h2>🎯 En acabar aquest mòdul</h2><ul>' + m.objectius.map(function (o) { return '<li>' + esc(o) + '</li>'; }).join('') + '</ul></div>';
    h += m.html;
    h += '<h2>Lliçons</h2><ol class="llista-lliçons">';
    m['lliçons'].forEach(function (lid, i) {
      var l = L[lid];
      h += '<li class="' + (st.done[lid] ? 'fet' : '') + '"><a href="#/l/' + lid + '"><span class="check"></span><span><span class="t">' + (i + 1) + '. ' + esc(l.titol) + '</span><small>' + (l.durada ? '⏱ ' + l.durada + ' min' : '') + (l.nivell ? ' · ' + esc(l.nivell) : '') + '</small></span></a></li>';
    });
    h += '</ol>';
    if (!m['lliçons'].length) h += '<p>Les lliçons d\'aquest mòdul encara s\'estan preparant.</p>';
    var pri = m['lliçons'].filter(function (x) { return !st.done[x]; })[0] || m['lliçons'][0];
    if (pri) h += '<p style="margin-top:1.5rem"><a class="btn-primari" href="#/l/' + pri + '">▶ ' + (n ? 'Continua' : 'Comença') + ' el mòdul</a></p>';
    return h;
  }

  function pLlico(lid) {
    var l = L[lid]; if (!l) return null;
    var m = M[l.modul], b = blocDe(l.modul), i = ORDRE.indexOf(lid);
    var ant = i > 0 ? L[ORDRE[i - 1]] : null, seg = i >= 0 && i < ORDRE.length - 1 ? L[ORDRE[i + 1]] : null;
    var pos = m['lliçons'].indexOf(lid) + 1;
    var h = '<div class="molla"><a href="#/">Inici</a> › ' + (b ? 'Bloc ' + b.num + ' › ' : '') + '<a href="#/m/' + l.modul + '">' + esc(numMod(l.modul)) + '. ' + esc(m.titol) + '</a></div>'
      + '<h1>' + esc(l.titol) + '</h1><div class="xips">'
      + '<span class="xip">Lliçó ' + pos + ' de ' + m['lliçons'].length + '</span>'
      + (l.durada ? '<span class="xip">⏱ ' + l.durada + ' min</span>' : '')
      + (l.nivell ? '<span class="xip">📶 ' + esc(l.nivell) + '</span>' : '')
      + (st.done[lid] ? '<span class="xip fet">✓ Feta</span>' : '')
      + (l.mostra ? '<span class="xip mostra">Mostra</span>' : '') + '</div>';
    if (l.objectius.length) h += '<div class="caixa"><h2>🎯 En aquesta lliçó aprendràs a…</h2><ul>' + l.objectius.map(function (o) { return '<li>' + esc(o) + '</li>'; }).join('') + '</ul></div>';
    if (l.material.length) {
      h += '<div class="caixa material"><h2>📎 Fitxers per practicar</h2><ul>' + l.material.map(function (f) {
        return '<li><a href="' + f.href + '" target="_blank" rel="noopener">' + (f.dir ? '📁 ' : '📄 ') + esc(f.name) + '</a>' + (f.exists ? '' : ' <span class="falta">(encara no disponible)</span>') + '</li>';
      }).join('') + '</ul><p class="nota-material">Són a la carpeta <code>05-material-practica</code> del curs. Tot és inventat: pots enganxar-ho a Claude sense por.</p></div>';
    }
    h += '<article class="contingut">' + l.html + '</article>';
    h += '<div class="fet-caixa"><button type="button" class="btn-fet' + (st.done[lid] ? ' actiu' : '') + '" id="btn-fet"><span class="quadre"></span><span id="txt-fet">' + (st.done[lid] ? 'Lliçó feta!' : 'Marca la lliçó com a feta') + '</span></button></div>';
    h += '<nav class="navegacio" aria-label="Lliçó anterior i següent">'
      + (ant ? '<a class="btn-nav" href="#/l/' + ant.id + '"><small>← Anterior</small>' + esc(ant.titol) + '</a>' : '<span></span>')
      + (seg ? '<a class="btn-nav seg" href="#/l/' + seg.id + '"><small>Següent →</small>' + esc(seg.titol) + '</a>' : '<a class="btn-nav seg" href="#/"><small>Fi →</small>Tornar a l\'inici</a>')
      + '</nav>';
    return h;
  }

  function pExtra(id) {
    var x = D.extres.filter(function (e) { return e.id === id; })[0]; if (!x) return null;
    return '<div class="molla"><a href="#/">Inici</a> › Extres</div><h1>' + esc(x.titol) + '</h1><article class="contingut">' + x.html + '</article>';
  }

  // ------------------------------------------------------------ cerca
  var IDX = ORDRE.map(function (id) { var l = L[id]; return { tipus: 'l', id: id, titol: l.titol, sub: numMod(l.modul) + '. ' + M[l.modul].titol, text: l.text, nt: norm(l.titol), nx: norm(l.text) }; })
    .concat(D.extres.map(function (x) { return { tipus: 'x', id: x.id, titol: x.titol, sub: 'Extres', text: x.text, nt: norm(x.titol), nx: norm(x.text) }; }));

  function ressalta(text, termes) {
    var nt = norm(text), marques = [];
    termes.forEach(function (t) { var p = 0, k; while ((k = nt.indexOf(t, p)) >= 0) { marques.push([k, k + t.length]); p = k + t.length; } });
    if (!marques.length) return esc(text);
    marques.sort(function (a, b) { return a[0] - b[0]; });
    var out = '', p = 0;
    marques.forEach(function (mk) { if (mk[0] < p) return; out += esc(text.slice(p, mk[0])) + '<mark>' + esc(text.slice(mk[0], mk[1])) + '</mark>'; p = mk[1]; });
    return out + esc(text.slice(p));
  }

  function pCerca(q) {
    var termes = norm(q).split(/\s+/).filter(function (t) { return t.length > 1; });
    var h = '<h1>Resultats per «' + esc(q) + '»</h1>';
    if (!termes.length) return h + '<p>Escriu almenys dues lletres.</p>';
    var res = IDX.map(function (e) {
      var ok = termes.every(function (t) { return e.nt.indexOf(t) >= 0 || e.nx.indexOf(t) >= 0; });
      if (!ok) return null;
      var score = 0; termes.forEach(function (t) { if (e.nt.indexOf(t) >= 0) score += 10; score += Math.min(5, e.nx.split(t).length - 1); });
      return { e: e, score: score };
    }).filter(Boolean).sort(function (a, b) { return b.score - a.score; });
    if (!res.length) return h + '<p>No he trobat res. Prova amb una altra paraula (per exemple: <em>mail</em>, <em>Excel</em>, <em>preu</em>, <em>mòbil</em>).</p>';
    h += '<p>' + res.length + (res.length === 1 ? ' lliçó trobada' : ' resultats') + '.</p><ul class="resultats">';
    res.slice(0, 40).forEach(function (r) {
      var e = r.e, k = e.nx.indexOf(termes[0]), frag = '';
      if (k >= 0) { var a = Math.max(0, k - 70), z = Math.min(e.text.length, k + 130); frag = (a ? '…' : '') + ressalta(e.text.slice(a, z), termes) + (z < e.text.length ? '…' : ''); }
      h += '<li><a href="#/' + e.tipus + '/' + e.id + '"><small>' + esc(e.sub) + '</small><span class="t">' + ressalta(e.titol, termes) + '</span><span class="frag">' + frag + '</span></a></li>';
    });
    return h + '</ul>';
  }

  var inputCerca = $('#cerca'), tCerca;
  inputCerca.addEventListener('input', function () {
    clearTimeout(tCerca);
    tCerca = setTimeout(function () {
      var q = inputCerca.value.trim();
      if (q.length >= 2) { history.replaceState(null, '', '#/cerca/' + encodeURIComponent(q)); ruta(); }
      else if (!q && /^#\/cerca/.test(location.hash)) { location.hash = '#/'; }
    }, 250);
  });
  inputCerca.addEventListener('keydown', function (e) { if (e.key === 'Enter') { var a = $('.resultats a'); if (a) a.click(); } });

  // ------------------------------------------------------------ interaccions dins la pàgina
  function copia(text, btn) {
    function ok() {
      btn.textContent = '✓ Copiat!'; btn.classList.add('ok');
      toast('Copiat! Ara enganxa\'l a Claude amb Ctrl+V');
      setTimeout(function () { btn.textContent = '📋 Copiar'; btn.classList.remove('ok'); }, 2500);
    }
    function alternativa() {
      var ta = document.createElement('textarea'); ta.value = text; ta.setAttribute('readonly', '');
      ta.style.position = 'fixed'; ta.style.top = '0'; ta.style.opacity = '0'; document.body.appendChild(ta);
      ta.select(); ta.setSelectionRange(0, text.length);
      var fet = false; try { fet = document.execCommand('copy'); } catch (e) {}
      document.body.removeChild(ta);
      if (fet) ok(); else toast('No s\'ha pogut copiar: selecciona el text i prem Ctrl+C');
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(ok, alternativa);
    else alternativa();
  }

  function pintaQuiz(q) {
    var qid = q.getAttribute('data-qid'), tria = st.quiz[qid], opcs = $$('.opcio', q), res = $('.quiz-resultat', q);
    opcs.forEach(function (o) { o.disabled = tria != null; o.className = 'opcio'; o.setAttribute('aria-pressed', 'false'); });
    if (tria == null) { res.hidden = true; return; }
    var encert = false;
    opcs.forEach(function (o) {
      var i = +o.getAttribute('data-i'), bona = o.getAttribute('data-ok') === '1';
      if (bona) o.classList.add('correcta');
      if (i === tria) { o.setAttribute('aria-pressed', 'true'); if (!bona) o.classList.add('incorrecta'); else encert = true; }
      if (!bona && i !== tria) o.classList.add('apagada');
    });
    var v = $('.quiz-veredicte', res);
    v.textContent = encert ? '✓ Correcte! Molt bé.' : '✗ No ben bé. La resposta correcta està marcada en verd.';
    v.className = 'quiz-veredicte ' + (encert ? 'be' : 'malament');
    res.hidden = false;
  }

  function activaPagina(lid) {
    $$('.copiar', main).forEach(function (b) { b.onclick = function () { copia($('.prompt-text', b.closest('.prompt')).textContent, b); }; });
    $$('.quiz', main).forEach(function (q) {
      var qid = q.getAttribute('data-qid');
      $$('.opcio', q).forEach(function (o) { o.onclick = function () { st.quiz[qid] = +o.getAttribute('data-i'); desa(); pintaQuiz(q); }; });
      $('.quiz-reset', q).onclick = function () { delete st.quiz[qid]; desa(); pintaQuiz(q); $('.opcio', q).focus(); };
      pintaQuiz(q);
    });
    var bf = $('#btn-fet');
    if (bf && lid) bf.onclick = function () {
      st.done[lid] = !st.done[lid]; if (!st.done[lid]) delete st.done[lid]; desa();
      bf.classList.toggle('actiu', !!st.done[lid]);
      $('#txt-fet').textContent = st.done[lid] ? 'Lliçó feta!' : 'Marca la lliçó com a feta';
      pintaProgres(); pintaMenu({ tipus: 'l', id: lid });
      if (st.done[lid]) {
        var m = M[L[lid].modul];
        if (fets(ORDRE) === ORDRE.length) toast('🎉 Has acabat tot el curs! Enhorabona!');
        else if (fets(m['lliçons']) === m['lliçons'].length) toast('🎉 Mòdul complet! Molt bona feina.');
        else toast('✓ Fet! Ves a la lliçó següent quan vulguis.');
      }
    };
  }

  // ------------------------------------------------------------ rutes
  function ruta() {
    var hsh = location.hash.replace(/^#\/?/, ''), parts = hsh.split('/'), r = { tipus: 'inici', id: null }, h = null;
    if (parts[0] === 'l' || parts[0] === 'm' || parts[0] === 'x') r = { tipus: parts[0], id: decodeURIComponent(parts[1] || '') };
    else if (parts[0] === 'cerca') r = { tipus: 'cerca', id: decodeURIComponent(parts.slice(1).join('/')) };
    if (r.tipus === 'l') { h = pLlico(r.id); if (h) { st.last = r.id; desa(); } }
    else if (r.tipus === 'm') h = pModul(r.id);
    else if (r.tipus === 'x') h = pExtra(r.id);
    else if (r.tipus === 'cerca') { h = pCerca(r.id); if (inputCerca.value.trim() !== r.id) inputCerca.value = r.id; }
    if (h == null) { r = { tipus: 'inici' }; h = pInici(); }
    if (r.tipus !== 'cerca') inputCerca.value = '';
    main.innerHTML = '<div class="pagina">' + h + '</div>';
    activaPagina(r.tipus === 'l' ? r.id : null);
    pintaMenu(r); pintaProgres();
    var t = r.tipus === 'l' ? L[r.id].titol : r.tipus === 'm' ? M[r.id].titol : null;
    document.title = (t ? t + ' — ' : '') + 'Curs de Claude';
    window.scrollTo(0, 0);
    if (r.tipus !== 'cerca') main.focus({ preventScroll: true });
    var act = $('.menu .actiu'); if (act && act.scrollIntoView && r.tipus !== 'cerca') act.scrollIntoView({ block: 'nearest' });
  }
  window.addEventListener('hashchange', ruta);
  ruta();
})();
