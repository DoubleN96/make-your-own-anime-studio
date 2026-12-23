// Renderiza las páginas a partir de window.STUDIO (assets/data.js, generado por build.py).
(() => {
  const D = window.STUDIO;
  const $ = (s, el = document) => el.querySelector(s);
  const esc = (s) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // Rutas del repo que tienen página propia en la web.
  const LOCAL = {
    "referencias/your_name_visual.md": ["tablero.html", "Tablero visual"],
    "plantillas/README.md": ["plantilla.html", "Plantilla"],
    "HERRAMIENTAS.md": ["herramientas.html", "Herramientas"],
    "produccion/FLUJO.md": ["flujo.html", "Flujo"],
    "produccion/yellow-string/README.md": ["yellow-string.html", "Caso Yellow String"],
  };
  const LABELS = { "imdb.com": "IMDb", "filmaffinity.com": "Filmaffinity", "wikipedia.org": "Wikipedia", "youtube.com": "YouTube", "wikidata.org": "Wikidata" };

  const label = (url) => {
    let host = url;
    try { host = new URL(url).hostname.replace(/^(www|m|es|en)\./, ""); } catch { /* deja la url */ }
    const key = Object.keys(LABELS).find((k) => host.endsWith(k));
    return key ? LABELS[key] : host;
  };
  const ytId = (url) => (url.match(/youtube\.com\/watch\?v=([\w-]{11})/) || url.match(/youtu\.be\/([\w-]{11})/) || [])[1];
  // Corta la puntuación final de una URL sin romper paréntesis equilibrados (p. ej. Your_Name_(album)).
  const trimUrl = (u) => {
    u = u.replace(/[.,;:]+$/, "");
    while (u.endsWith(")") && (u.match(/\(/g) || []).length < (u.match(/\)/g) || []).length) u = u.slice(0, -1);
    return u;
  };

  // Markdown en línea mínimo: `code`, **negrita**, [texto](url), URLs sueltas y rutas del repo.
  function md(src, { collect } = {}) {
    const keep = [];
    const stash = (html) => `\u0000${keep.push(html) - 1}\u0000`;
    let s = src
      .replace(/`([^`]+)`/g, (_, c) => LOCAL[c] ? c : stash(`<code>${esc(c)}</code>`))
      .replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+(?:\([^\s)]*\))?[^\s)]*)\)/g, (_, t, u) => stash(`<a href="${esc(u)}" target="_blank" rel="noopener">${esc(t)}</a>`))
      .replace(/https?:\/\/[^\s<]+/g, (raw) => {
        const u = trimUrl(raw), rest = raw.slice(u.length);
        if (collect) { collect.push(u); return rest; }
        return stash(`<a href="${esc(u)}" target="_blank" rel="noopener">${esc(label(u))} ↗</a>`) + rest;
      });
    for (const [path, [href, name]] of Object.entries(LOCAL)) s = s.split(path).join(stash(`<a href="${href}">${name} →</a>`));
    s = esc(s).replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
    return s.replace(/\u0000(\d+)\u0000/g, (_, i) => keep[+i])
      .replace(/\s*\(\s*\)/g, "").replace(/\s+([.,;:])/g, "$1").replace(/(?:[.,;:]\s*){2,}/g, (m) => m.trim()[0] + " ");
  }

  const ytButton = (id, title) =>
    `<button class="yt" type="button" data-yt="${id}" aria-label="Reproducir tráiler: ${esc(title)}"><span>Ver tráiler oficial · YouTube</span></button>`;

  const toast = (() => {
    const el = Object.assign(document.createElement("div"), { className: "toast", role: "status" });
    document.body.append(el);
    let t;
    return (msg) => { el.textContent = msg; el.classList.add("on"); clearTimeout(t); t = setTimeout(() => el.classList.remove("on"), 1600); };
  })();

  async function copy(text, btn) {
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      const ta = Object.assign(document.createElement("textarea"), { value: text });
      document.body.append(ta); ta.select(); document.execCommand("copy"); ta.remove();
    }
    toast("Copiado");
    if (btn) { btn.dataset.done = ""; setTimeout(() => delete btn.dataset.done, 1400); }
  }

  const copyBox = (text, id) =>
    `<div class="prompt"><pre id="${id}">${esc(text)}</pre><button class="copy" type="button" data-copy="${id}">Copiar</button></div>`;

  // Delegación global: botones de copiar, muestras de color y reproductores.
  document.addEventListener("click", (e) => {
    const c = e.target.closest("[data-copy]");
    if (c) return copy(document.getElementById(c.dataset.copy).textContent, c);
    const h = e.target.closest("[data-hex]");
    if (h) return copy(h.dataset.hex, null);
    const y = e.target.closest("[data-yt]");
    if (y) {
      y.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${y.dataset.yt}?autoplay=1" title="Tráiler" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>`;
      y.removeAttribute("data-yt");
    }
  });

  // ---------- Referencias ----------
  function renderRefs(el, groups) {
    el.innerHTML = groups.map((g) => {
      const cards = g.items.map((it) => {
        const urls = [];
        // Las URLs pasan a chips/reproductor; quitamos la frase «Tráiler …:» que las presentaba.
        const body = md(it.body, { collect: urls }).replace(/\s*Tráiler[^.]*$/, "").replace(/[\s:,;]+$/, "").replace(/^[\s.,;:]+/, "");
        const yt = urls.map(ytId).find(Boolean);
        const links = urls.filter((u) => !ytId(u));
        return `<article class="card">
          <h3>${md(it.title)}</h3>
          ${yt ? ytButton(yt, it.title) : ""}
          ${body.trim() ? `<p>${body}</p>` : ""}
          ${it.notes.map((n) => `<div class="note"><b>${esc(n.label)}</b><p>${md(n.text)}</p></div>`).join("")}
          ${links.length ? `<div class="chips">${links.map((u) => `<a class="chip" href="${esc(u)}" target="_blank" rel="noopener">${esc(label(u))} ↗</a>`).join("")}</div>` : ""}
        </article>`;
      }).join("");
      return `<section class="ref-group"><h2>${esc(g.title)} <small>${String(g.items.length).padStart(2, "0")}</small></h2>
        <div class="cards${g.items.length > 2 ? " cards--3" : ""}">${cards}</div></section>`;
    }).join("");
  }

  // ---------- Tablero visual ----------
  const swatch = (hex) => `<button class="sw" type="button" data-hex="${hex}" style="--c:${hex}" title="Copiar ${hex}"><i></i>${hex}</button>`;

  function renderBoard() {
    const B = D.board;
    $("#board-intro").innerHTML = B.intro.map((l) => `<p>${md(l)}</p>`).join("");
    $("#shots").innerHTML = B.shots.map((s) => `
      <article class="card shot" id="plano-${s.n}">
        <div class="grad" style="background:linear-gradient(180deg, ${s.hex.join(", ")})"><span class="n">${String(s.n).padStart(2, "0")}</span></div>
        <div class="body">
          <h3>${esc(s.title)}</h3>
          <div class="swatches">${s.hex.map(swatch).join("")}</div>
          <div class="meta">
            <div><b>Por qué funciona</b><p>${md(s.why)}</p></div>
            <div><b>Luz</b><p>${md(s.light)}</p></div>
            <div><b>Ejemplo</b><p>${md(s.example)}</p></div>
          </div>
          ${copyBox(s.prompt, `p${s.n}`)}
        </div>
      </article>`).join("");
    $("#look").innerHTML = `<div class="look">${copyBox(B.look, "look-text")}</div>`;
    const groups = [...new Set(B.palette.map((p) => p.group))];
    $("#palette").innerHTML = groups.map((g) => `<div class="pal"><h3>${esc(g)}</h3><div class="pal-row">${
      B.palette.filter((p) => p.group === g).map((p) => `<button class="chipcolor" type="button" data-hex="${p.hex}" style="--c:${p.hex}" title="Copiar ${p.hex}"><i></i><span><code>${p.hex}</code><br>${md(p.use)}</span></button>`).join("")
    }</div></div>`).join("");
    $("#sources").innerHTML = B.sources.map((l) => `<li>${md(l)}</li>`).join("");
  }

  // ---------- Constructor de prompt ----------
  function renderBuilder() {
    const KEY = "mya-builder-v1";
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch { /* sin almacenamiento: empezamos en blanco */ }
    const lookLines = (prefix) => D.board.look.split("\n").filter((l) => l.startsWith(prefix + ":")).map((l) => l.slice(prefix.length + 1).trim()).join("\n");
    const presets = { STYLE: lookLines("STYLE") + "\n" + lookLines("COLOR") + "\n" + lookLines("MOOD"), LIGHTING: lookLines("LIGHTING") };

    $("#fields").innerHTML = D.template.map((t, i) => `
      <div class="field">
        <label for="f${i}"><span>${String(i + 1).padStart(2, "0")}</span>${esc(t.key)}</label>
        <small>${md(t.desc)}</small>
        <textarea id="f${i}" data-key="${esc(t.key)}" rows="3" placeholder="${esc(t.key.toLowerCase())}…">${esc(saved[t.key] || "")}</textarea>
        ${presets[t.key] ? `<button class="btn" type="button" data-preset="${esc(t.key)}">+ Insertar look Shinkai</button>` : ""}
      </div>`).join("");

    const out = $("#assembled"), count = $("#count");
    const update = () => {
      const vals = {};
      const parts = [...document.querySelectorAll("#fields textarea")].map((ta) => {
        const v = ta.value.trim();
        vals[ta.dataset.key] = ta.value;
        return v ? `${ta.dataset.key}:\n${v}` : "";
      }).filter(Boolean);
      out.textContent = parts.length ? parts.join("\n\n") : "Rellena las secciones y el prompt aparece aquí, en orden.";
      count.textContent = `${parts.length}/${D.template.length} secciones · ${out.textContent.length} caracteres`;
      try { localStorage.setItem(KEY, JSON.stringify(vals)); } catch { /* no persistimos */ }
    };
    $("#fields").addEventListener("input", update);
    $("#fields").addEventListener("click", (e) => {
      const b = e.target.closest("[data-preset]");
      if (!b) return;
      const ta = b.parentElement.querySelector("textarea");
      ta.value = (ta.value.trim() ? ta.value.trim() + "\n" : "") + presets[b.dataset.preset];
      update();
    });
    $("#reset").addEventListener("click", () => {
      document.querySelectorAll("#fields textarea").forEach((ta) => (ta.value = ""));
      update();
    });
    update();
  }

  // ---------- Caso Yellow String ----------
  function renderProduction() {
    const P = D.production;
    $("#ys-prompts").innerHTML = P.prompts.map((p, i) => `<details class="card"><summary><b>${esc(p.name)}</b></summary>${copyBox(p.text, `ys${i}`)}</details>`).join("");
    $("#ys-cues").innerHTML = P.cues.map((c, i) => `<article class="card"><h3>${esc(c.name)} <small>${esc(c.time)}</small></h3>${copyBox(c.text, `cue${i}`)}</article>`).join("");
  }

  // ---------- Herramientas ----------
  function renderTools() {
    const T = D.tools;
    $("#tools-intro").innerHTML = T.intro.map((l) => `<p>${md(l)}</p>`).join("");
    renderRefs($("#tools"), T.groups);
    $("#unchecked").innerHTML = md(T.unchecked);
  }

  // ---------- Flujo ----------
  // Bloques de markdown que usa FLUJO.md: párrafos, listas, tablas y código.
  const blocks = (src) => src.trim().split(/\n{2,}/).map((b) => {
    if (b.startsWith("```")) return copyBox(b.replace(/^```\n?|\n?```$/g, ""), `code${blocks.n = (blocks.n || 0) + 1}`);
    const lines = b.split("\n");
    if (b.startsWith("|")) {
      const [head, , ...rows] = lines.map((l) => l.slice(1, -1).split("|").map((c) => c.trim()));
      return `<div class="tbl-wrap"><table class="tbl${head.length === 3 ? " tbl--stack" : ""}"><thead><tr>${head.map((c) => `<th scope="col">${esc(c)}</th>`).join("")}</tr></thead><tbody>${
        rows.map((r) => `<tr>${r.map((c, i) => `<td data-label="${esc(head[i])}">${md(c)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
    }
    const li = lines.filter((l) => l.startsWith("- "));
    const p = lines.filter((l) => !l.startsWith("- ")).join(" ");
    return (p ? `<p>${md(p)}</p>` : "") + (li.length ? `<ul class="lessons">${li.map((l) => `<li>${md(l.slice(2))}</li>`).join("")}</ul>` : "");
  }).join("");

  function renderFlow() {
    const F = D.flow, kickers = ["Presupuesto", "Continuidad", "Sonido", "Formatos", "Arreglos"];
    $("#steps").innerHTML = F.steps.map((s) => `<li><h3>${esc(s.title)}</h3><div>${s.body.map((l) => `<p${l.startsWith("**Puerta") ? ' class="gate"' : ""}>${md(l)}</p>`).join("")}</div></li>`).join("");
    $("#annexes").innerHTML = F.sections.map((s, i) => {
      const [top, ...subs] = s.body.split(/^### /m), [, note, rest = ""] = top.match(/^(.*)\n*([^]*)$/);
      const part = (x) => { const [, h, body] = x.match(/^(.*)\n([^]*)$/); return `<h3>${esc(h)}</h3>${blocks(body)}`; };
      const cards = subs.length && !subs[0].includes("\n|");
      return `<section class="section" id="${kickers[i].toLowerCase()}"><div class="wrap">
        <div class="section-head"><div><p class="kicker">${kickers[i]}</p><h2>${esc(s.title)}</h2></div><p class="lede">${md(note)}</p></div>
        <div class="prose">${rest.trim() ? blocks(rest) : ""}</div>
        ${cards ? `<div class="cards">${subs.map((x) => `<article class="card">${part(x)}</article>`).join("")}</div>` : subs.map((x) => `<div class="fix-group">${part(x)}</div>`).join("")}
      </div></section>`;
    }).join("");
  }

  // ---------- Biblioteca de prompts ----------
  function renderLibrary() {
    $("#library").innerHTML = D.library.map((g, i) => `<section class="ref-group"><h2>${esc(g.title)} <small>${String(g.items.length).padStart(2, "0")}</small></h2><div class="cards${g.items.length > 2 ? " cards--3" : ""}">${
      g.items.map((p, k) => `<article class="card"><h3>${esc(p.title)}</h3><p>${md(p.when)}</p><div class="note"><b>${md(p.section)}</b><p>${md(p.status)}</p></div>${copyBox(p.text, `lib${i}-${k}`)}</article>`).join("")
    }</div></section>`).join("");
  }

  // En móvil el menú se desplaza: deja a la vista la pestaña actual.
  const tab = $(".nav [aria-current]");
  if (tab) tab.parentElement.scrollLeft = tab.offsetLeft - tab.parentElement.offsetLeft - 16;

  const page = document.body.dataset.page;
  if (page === "referencias") renderRefs($("#refs"), D.references);
  if (page === "tablero") renderBoard();
  if (page === "plantilla") { renderBuilder(); renderLibrary(); }
  if (page === "herramientas") renderTools();
  if (page === "flujo") renderFlow();
  if (page === "yellow-string") renderProduction();
  if (page === "creditos") $("#c-sources").innerHTML = D.board.sources.map((l) => `<li>${md(l)}</li>`).join("");
})();
