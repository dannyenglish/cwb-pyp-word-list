/* Wordlist — static site, no build step. */
(() => {
  "use strict";

  const LS_PREFIX = "wordlist:override:";
  const state = {
    manifest: null,
    cache: new Map(),      // id -> collection object
    currentId: null,
    query: "",
    searchIndex: null,
    searchRequest: 0,
    collapsedSections: new Set(),
    sidebarInitialized: false
  };

  /* ------------------------------------------------------------ helpers -- */
  const $ = (sel, root = document) => root.querySelector(sel);
  const el = (tag, cls, html) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  };
  const esc = (s) => String(s == null ? "" : s)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");

  function hl(text, q) {
    const safe = esc(text);
    if (!q) return safe;
    try {
      const re = new RegExp("(" + q.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig");
      return safe.replace(re, "<mark>$1</mark>");
    } catch (e) { return safe; }
  }

  function getOverride(id) {
    try {
      const raw = localStorage.getItem(LS_PREFIX + id);
      return raw ? JSON.parse(raw) : null;
    } catch (e) { return null; }
  }

  function overrideIds() {
    return Object.keys(localStorage)
      .filter((k) => k.startsWith(LS_PREFIX))
      .map((k) => k.slice(LS_PREFIX.length));
  }

  function sectionCollections(s) {
    return s.groups ? s.groups.flatMap((g) => g.collections) : s.collections;
  }

  function findCollection(id) {
    for (const s of state.manifest.sections) {
      const c = sectionCollections(s).find((x) => x.id === id);
      if (c) return { section: s, collection: c };
    }
    return null;
  }

  async function loadCollection(id) {
    if (state.cache.has(id)) return state.cache.get(id);
    const found = findCollection(id);
    if (!found) throw new Error("Unknown collection: " + id);
    let data = getOverride(id);
    if (!data) {
      const res = await fetch(found.collection.file, { cache: "no-cache" });
      if (!res.ok) throw new Error("Failed to load " + found.collection.file);
      data = await res.json();
    }
    data.id = id;
    data.title = data.title || found.collection.title;
    data.subtitle = data.subtitle || found.collection.subtitle;
    data.groups = (data.groups || []).map((g, gi) => ({
      id: g.id || "g" + gi,
      title: g.title || "Group " + (gi + 1),
      note: g.note || "",
      patterns: Array.isArray(g.patterns) ? g.patterns : (g.patterns ? [g.patterns] : []),
      grammar: g.grammar || "",
      words: (g.words || []).map((w) => ({
        en: w.en || "",
        pos: w.pos || "",
        zh: w.zh || "",
        ex: w.ex || ""
      }))
    }));
    state.cache.set(id, data);
    return data;
  }

  function countWords(coll) {
    return coll.groups.reduce((n, g) => n + g.words.length, 0);
  }

  function flatWords(coll) {
    const out = [];
    coll.groups.forEach((g) => g.words.forEach((w) => out.push({ g: g.title, w })));
    return out;
  }

  function exportCollection(coll) {
    const rows = [
      ["Group", "English", "Part of speech", "Chinese", "Example"],
      ...flatWords(coll).map(({ g, w }) => [g, w.en, w.pos, w.zh, w.ex])
    ];
    const csv = "\uFEFF" + rows.map((row) =>
      row.map((value) => `"${String(value || "").replace(/"/g, '""')}"`).join(",")
    ).join("\r\n");
    const url = URL.createObjectURL(new Blob([csv], { type: "text/csv;charset=utf-8" }));
    const link = el("a");
    link.href = url;
    link.download = `${coll.id}.csv`;
    document.body.appendChild(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function openFlashcards(coll, trigger) {
    const cards = flatWords(coll).map(({ g, w }) => ({ group: g, word: w }));
    if (!cards.length) return;

    const dialog = el("dialog", "flashcard-dialog");
    dialog.setAttribute("aria-labelledby", "flashcard-title");
    dialog.setAttribute("aria-describedby", "flashcard-progress");
    dialog.innerHTML = `
      <div class="flashcard-inner">
        <div class="flashcard-head">
          <div>
            <div class="page-eyebrow">FLASHCARDS</div>
            <h2 class="flashcard-title" id="flashcard-title">${esc(coll.title)}</h2>
          </div>
          <button class="chip flashcard-close" type="button" aria-label="关闭卡片">✕</button>
        </div>
        <p class="flashcard-progress" id="flashcard-progress" aria-live="polite"></p>
        <button class="flashcard-face" type="button"></button>
        <div class="flashcard-controls">
          <button class="chip" type="button" data-action="previous">上一个</button>
          <button class="chip" type="button" data-action="shuffle">🔀 洗牌</button>
          <button class="chip" type="button" data-action="next">下一个</button>
        </div>
      </div>`;

    let index = 0;
    let revealed = false;
    const face = $(".flashcard-face", dialog);
    const progress = $(".flashcard-progress", dialog);
    const renderCard = () => {
      const card = cards[index];
      progress.textContent = `第 ${index + 1} / ${cards.length} 张 · ${card.group}`;
      face.setAttribute("aria-label", revealed ? "显示英文单词" : "翻开卡片查看答案");
      face.innerHTML = revealed
        ? `<span class="flashcard-label">答案</span>
          <strong>${esc(card.word.zh || "（暂无中文翻译）")}</strong>
          <span class="flashcard-context">${esc(card.word.en)}${card.word.pos ? ` · ${esc(card.word.pos)}` : ""}</span>
          ${card.word.ex ? `<span class="flashcard-example">${esc(card.word.ex)}</span>` : ""}`
        : `<span class="flashcard-label">ENGLISH</span>
          <strong>${esc(card.word.en)}</strong>
          <span class="flashcard-hint">点击卡片翻看答案</span>`;
    };
    const move = (offset) => {
      index = (index + offset + cards.length) % cards.length;
      revealed = false;
      renderCard();
    };

    face.addEventListener("click", () => {
      revealed = !revealed;
      renderCard();
    });
    $(".flashcard-close", dialog).addEventListener("click", () => dialog.close());
    $('[data-action="previous"]', dialog).addEventListener("click", () => move(-1));
    $('[data-action="next"]', dialog).addEventListener("click", () => move(1));
    $('[data-action="shuffle"]', dialog).addEventListener("click", () => {
      for (let i = cards.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [cards[i], cards[j]] = [cards[j], cards[i]];
      }
      index = 0;
      revealed = false;
      renderCard();
    });
    dialog.addEventListener("close", () => {
      dialog.remove();
      if (trigger.isConnected) trigger.focus();
    }, { once: true });

    document.body.appendChild(dialog);
    renderCard();
    dialog.showModal();
    face.focus();
  }

  function toast(msg, ms = 2000) {
    const t = $("#toast");
    t.textContent = msg;
    t.hidden = false;
    clearTimeout(toast._t);
    toast._t = setTimeout(() => { t.hidden = true; }, ms);
  }

  /* ------------------------------------------------------------ sidebar -- */
  function renderSidebar() {
    const sb = $("#sidebar");
    sb.innerHTML = "";

    const activeCollection = state.currentId && findCollection(state.currentId);
    const activeSectionId = activeCollection
      ? activeCollection.section.id
      : location.hash.startsWith("#/s/") ? decodeURIComponent(location.hash.slice(4)) : null;
    if (!state.sidebarInitialized) {
      state.manifest.sections.forEach((s) => {
        if (s.id !== activeSectionId) state.collapsedSections.add(s.id);
      });
      state.sidebarInitialized = true;
    }

    const home = el("a", "nav-item" + (location.hash === "" || location.hash === "#/" ? " active" : ""));
    home.href = "#/";
    home.innerHTML = "<span>🏠 全部词表</span>";
    const wrap = el("div", "nav-section");
    wrap.appendChild(home);
    sb.appendChild(wrap);

    state.manifest.sections.forEach((s) => {
      const box = el("div", "nav-section");
      const collapsed = state.collapsedSections.has(s.id);
      const panelId = "nav-panel-" + s.id;
      const title = el("button", "nav-section-title nav-section-toggle");
      title.type = "button";
      title.setAttribute("aria-expanded", String(!collapsed));
      title.setAttribute("aria-controls", panelId);
      title.innerHTML = `<span>${esc(s.title)}</span><span class="nav-chevron" aria-hidden="true">⌄</span>`;
      box.appendChild(title);

      const panel = el("div", "nav-section-content");
      panel.id = panelId;
      panel.hidden = collapsed;
      const addColl = (c) => {
        const a = el("a", "nav-item");
        a.href = "#/c/" + c.id;
        if (state.currentId === c.id) a.classList.add("active");
        const ov = getOverride(c.id);
        let n = c.count;
        if (ov && ov.groups) n = ov.groups.reduce((x, g) => x + (g.words || []).length, 0);
        else if (state.cache.has(c.id)) n = countWords(state.cache.get(c.id));
        a.innerHTML = `<span>${esc(c.short || c.title)}</span><span class="nav-count">${n || "—"}</span>`;
        panel.appendChild(a);
      };

      if (s.groups) {
        s.groups.forEach((g) => {
          panel.appendChild(el("div", "nav-sub", esc(g.title)));
          g.collections.forEach(addColl);
        });
      } else {
        s.collections.forEach(addColl);
      }
      title.addEventListener("click", () => {
        const shouldCollapse = !state.collapsedSections.has(s.id);
        if (shouldCollapse) state.collapsedSections.add(s.id);
        else state.collapsedSections.delete(s.id);
        panel.hidden = shouldCollapse;
        title.setAttribute("aria-expanded", String(!shouldCollapse));
      });
      box.appendChild(panel);
      sb.appendChild(box);
    });

  }

  /* --------------------------------------------------------------- home -- */
  function renderHome() {
    const st = state.manifest.site || {};
    const totalCollections = state.manifest.sections.reduce((n, s) => n + sectionCollections(s).length, 0);
    const totalWords = state.manifest.sections.reduce(
      (n, s) => n + sectionCollections(s).reduce((m, c) => m + (c.count || 0), 0), 0);

    const c = $("#content");
    c.innerHTML = `
      <div class="hero">
        <h1>${esc(st.title || "Wordlist")}</h1>
        <p>${esc(st.subtitle || "")} — 按体系、级别、单元整理的在线单词表。支持全站搜索、卡片记忆、打印与 CSV 导出。</p>
        <div class="hero-stats">
          <div class="hero-stat"><b>${state.manifest.sections.length}</b><span>体系 Series</span></div>
          <div class="hero-stat"><b>${totalCollections}</b><span>词表 Lists</span></div>
          <div class="hero-stat"><b>${totalWords.toLocaleString()}</b><span>词条 Entries</span></div>
        </div>
      </div>
    `;

    state.manifest.sections.forEach((s) => {
      const block = el("section", "section-block");
      const words = sectionCollections(s).reduce((n, x) => n + (x.count || 0), 0);
      block.innerHTML = `<div class="section-head">
          <h2>${esc(s.title)}</h2>
          <span class="pill">${words} 词</span>
          <span class="rule"></span>
        </div>`;

      const addGrid = (colls) => {
        const grid = el("div", "card-grid");
        colls.forEach((col) => {
          const a = el("a", "card");
          a.href = "#/c/" + col.id;
          const empty = !col.count;
          a.innerHTML = `
            <div class="card-title">${esc(col.title)}</div>
            <div class="card-sub">${esc(col.subtitle || "")}</div>
            <div class="card-meta">
              <span class="pill${empty ? " warn" : ""}">${empty ? "待录入" : col.count + " 词"}</span>
            </div>`;
          grid.appendChild(a);
        });
        block.appendChild(grid);
      };

      if (s.groups) {
        s.groups.forEach((g) => {
          block.appendChild(el("div", "grade-head", esc(g.title)));
          addGrid(g.collections);
        });
      } else {
        addGrid(s.collections);
      }
      c.appendChild(block);
    });
  }

  /* --------------------------------------------------------- collection -- */
  async function renderCollection(id) {
    state.currentId = id;
    renderSidebar();
    const c = $("#content");
    c.innerHTML = `<div class="empty">载入中…</div>`;

    let coll;
    try {
      coll = await loadCollection(id);
    } catch (e) {
      c.innerHTML = `<div class="empty"><b>加载失败</b><br>${esc(e.message)}</div>`;
      return;
    }
    const found = findCollection(id);
    const total = countWords(coll);

    const hasPos = coll.groups.some((g) => g.words.some((w) => w.pos));
    const hasEx = coll.groups.some((g) => g.words.some((w) => w.ex));
    const hasZh = coll.groups.some((g) => g.words.some((w) => w.zh));

    c.innerHTML = `
      <div class="crumb"><a href="#/">全部词表</a><span>/</span>
        <a href="#/s/${esc(found.section.id)}">${esc(found.section.title)}</a><span>/</span>
        <span>${esc(coll.title)}</span></div>
      <div class="coll-head">
        <h1 class="coll-title">${esc(coll.title)}</h1>
        <p class="coll-sub">${esc(coll.subtitle || "")} · ${total} 词 · ${coll.groups.length} 个分组</p>
      </div>
      <div class="toolbar" id="toolbar"></div>
      <div id="callout"></div>
      <div id="groups"></div>
    `;

    if (total === 0) {
      $("#callout", c).innerHTML = `<div class="empty" style="margin-top:16px">
        <b>这个词表还没有录入单词。</b><br>
        更新词表文件 <code>${esc(found.collection.file)}</code> 并提交后，页面就会自动更新。
        下面的分组结构可以先保留。
      </div>`;
    }

    const tb = $("#toolbar", c);
    const chip = (label, fn) => {
      const b = el("button", "chip", esc(label));
      b.onclick = fn;
      return b;
    };
    coll.groups.forEach((g) => {
      if (!g.words.length) return;
      tb.appendChild(chip(g.title, () => {
        const t = document.getElementById("grp-" + g.id);
        if (t) t.scrollIntoView({ behavior: "smooth", block: "start" });
      }));
    });
    tb.appendChild(el("span", "spacer"));
    if (total) {
      const flashcardBtn = chip("🧠 卡片记忆", () => openFlashcards(coll, flashcardBtn));
      tb.appendChild(flashcardBtn);
      tb.appendChild(chip("⬇ 导出 CSV", () => exportCollection(coll)));
    }
    const printBtn = chip("🖨 打印", () => window.print());
    tb.appendChild(printBtn);

    const wrap = $("#groups", c);
    coll.groups.forEach((g, gi) => {
      const sec = el("section", "group");
      sec.id = "grp-" + g.id;
      sec.dataset.group = g.id;
      sec.innerHTML = `<div class="group-head">
          <h3>${esc(g.title)}</h3>
          <span class="count" data-role="gcount">${g.words.length} 词</span>
        </div>`;

      const hasMeta = g.note || g.grammar || (g.patterns && g.patterns.length);
      if (hasMeta) {
        const meta = el("div", "unit-meta");
        if (g.note) meta.appendChild(el("div", "unit-note", esc(g.note)));
        if (g.patterns && g.patterns.length) {
          meta.appendChild(el("div", "unit-line",
            `<span class="tag">句型</span><span class="unit-body">${g.patterns.map((p) => esc(p)).join(" · ")}</span>`));
        }
        if (g.grammar) {
          meta.appendChild(el("div", "unit-line",
            `<span class="tag">语法</span><span class="unit-body">${esc(g.grammar)}</span>`));
        }
        sec.appendChild(meta);
      }

      if (!g.words.length) {
        sec.appendChild(el("div", "empty slim", "还没有单词"));
      } else if (!hasPos && !hasZh && !hasEx) {
        /* pure English wordlist (ESL) — a multi-column list reads better than a 1-column table */
        const cloud = el("div", "word-cloud");
        g.words.forEach((w, wi) => {
          const s = el("span", "wchip");
          s.dataset.search = w.en.toLowerCase();
          s.innerHTML = `<i>${wi + 1}</i>${hl(w.en, state.query)}`;
          cloud.appendChild(s);
        });
        sec.appendChild(cloud);
      } else {
        const table = el("table", "word-table");
        table.innerHTML = `<thead><tr>
            <th class="idx">#</th><th>Word</th>
            ${hasPos ? '<th class="pos">词性</th>' : ""}
            ${hasZh ? '<th class="zh">中文</th>' : ""}
            ${hasEx ? '<th class="ex">例句</th>' : ""}
          </tr></thead>`;
        const tbody = el("tbody");
        g.words.forEach((w, wi) => {
          const tr = el("tr");
          tr.dataset.search = (w.en + " " + w.zh + " " + w.ex + " " + w.pos).toLowerCase();
          tr.innerHTML = `
            <td class="idx">${wi + 1}</td>
            <td class="en">${hl(w.en, state.query)}</td>
            ${hasPos ? `<td class="pos">${esc(w.pos)}</td>` : ""}
            ${hasZh ? `<td class="zh">${hl(w.zh, state.query)}</td>` : ""}
            ${hasEx ? `<td class="ex">${esc(w.ex)}</td>` : ""}`;
          tr.dataset.idx = wi;
          tbody.appendChild(tr);
        });
        table.appendChild(tbody);
        sec.appendChild(table);
      }
      wrap.appendChild(sec);
    });

    filterCurrent();
  }

  function filterCurrent() {
    const q = state.query.trim().toLowerCase();
    document.querySelectorAll(".group").forEach((sec) => {
      const items = sec.querySelectorAll("[data-search]");
      let visible = 0;
      items.forEach((it) => {
        const hit = !q || (it.dataset.search || "").includes(q);
        it.hidden = !hit;
        if (hit) visible++;
      });
      const cnt = sec.querySelector('[data-role="gcount"]');
      if (cnt) cnt.textContent = q ? `${visible} / ${items.length} 词` : `${items.length} 词`;
      if (items.length) sec.style.display = visible || !q ? "" : "none";
    });
  }

  /* ---------------------------------------------------------- section -- */
  function renderSection(id) {
    const s = state.manifest.sections.find((x) => x.id === id);
    const c = $("#content");
    if (!s) { renderHome(); return; }
    state.currentId = null;
    const all = sectionCollections(s);
    c.innerHTML = `<div class="page-head">
        <div class="page-eyebrow">Series</div>
        <h1 class="page-title">${esc(s.title)}</h1>
        <p class="page-sub">${all.length} 个词表</p>
      </div>`;

    const addGrid = (colls) => {
      const grid = el("div", "card-grid");
      colls.forEach((col) => {
        const a = el("a", "card");
        a.href = "#/c/" + col.id;
        a.innerHTML = `<div class="card-title">${esc(col.title)}</div>
          <div class="card-sub">${esc(col.subtitle || "")}</div>
          <div class="card-meta"><span class="pill${col.count ? "" : " warn"}">${col.count ? col.count + " 词" : "待录入"}</span></div>`;
        grid.appendChild(a);
      });
      c.appendChild(grid);
    };

    if (s.groups) {
      s.groups.forEach((g) => {
        c.appendChild(el("div", "grade-head", esc(g.title)));
        addGrid(g.collections);
      });
    } else {
      addGrid(s.collections);
    }
  }

  /* ----------------------------------------------------------- search -- */
  async function buildSearchIndex() {
    const ids = state.manifest.sections.flatMap((s) => sectionCollections(s).map((x) => x.id));
    const collections = await Promise.all(ids.map(async (id) => {
      const meta = findCollection(id);
      if (!meta) throw new Error("Unknown collection: " + id);
      return { coll: await loadCollection(id), section: meta.section.title };
    }));
    return collections.flatMap(({ coll, section }) => coll.groups.flatMap((g) =>
      g.words.map((w) => ({
        w,
        group: g.title,
        coll,
        section,
        searchText: (w.en + " " + w.zh + " " + w.ex + " " + w.pos).toLowerCase()
      }))
    ));
  }

  function getSearchIndex() {
    if (!state.searchIndex) {
      state.searchIndex = buildSearchIndex().catch((error) => {
        state.searchIndex = null;
        throw error;
      });
    }
    return state.searchIndex;
  }

  async function globalSearch(q) {
    const request = ++state.searchRequest;
    const query = q.trim().toLowerCase();
    const c = $("#content");
    c.innerHTML = `<div class="page-head">
        <div class="page-eyebrow">Search</div>
        <h1 class="page-title">“${esc(q)}”</h1>
        <p class="page-sub">全站搜索中…</p></div><div id="sres"></div>`;
    const box = $("#sres", c);

    let index;
    try {
      index = await getSearchIndex();
    } catch (error) {
      if (request !== state.searchRequest) return;
      console.error("Global search failed", error);
      box.innerHTML = `<div class="empty">全站搜索暂时无法完成，请刷新页面后重试。</div>`;
      return;
    }
    if (request !== state.searchRequest) return;
    const results = index.filter((entry) => entry.searchText.includes(query));

    if (!results.length) {
      box.innerHTML = `<div class="empty">没有找到匹配的词条。<br>试试更短的词，或检查对应词表是否已收录。</div>`;
      return;
    }
    box.innerHTML = `<p class="page-sub" style="margin-bottom:10px">共 ${results.length} 条结果</p>`;
    const list = el("div");
    results.slice(0, 300).forEach((r) => {
      const a = el("a", "result-hit");
      a.href = "#/c/" + r.coll.id;
      a.innerHTML = `<span class="en" style="font-weight:600">${hl(r.w.en, q)}</span>
        ${r.w.pos ? `<span class="pos" style="color:var(--text-faint);font-size:12px;font-style:italic">${esc(r.w.pos)}</span>` : ""}
        <span class="zh" style="color:var(--text-soft)">${hl(r.w.zh, q)}</span>
        <span class="path">${esc(r.section)} / ${esc(r.coll.title)} / ${esc(r.group)}</span>`;
      list.appendChild(a);
    });
    box.appendChild(list);
  }

  /* ------------------------------------------------------------ router -- */
  async function route() {
    const openDialog = $("dialog.flashcard-dialog[open]");
    if (openDialog) openDialog.close();
    state.searchRequest++;
    const hash = location.hash || "#/";
    state.query = $("#search").value.trim();
    $("#search-clear").hidden = !state.query;

    if (hash.startsWith("#/c/")) {
      const id = decodeURIComponent(hash.slice(4));
      state.currentId = id;
      renderSidebar();
      await renderCollection(id);
    } else if (hash.startsWith("#/s/")) {
      renderSection(decodeURIComponent(hash.slice(4)));
      renderSidebar();
    } else if (hash.startsWith("#/search/")) {
      await globalSearch(decodeURIComponent(hash.slice(9)));
    } else {
      state.currentId = null;
      renderHome();
      renderSidebar();
    }
    $("#sidebar").classList.remove("open");
    window.scrollTo({ top: 0 });
  }

  /* -------------------------------------------------------------- init -- */
  async function init() {
    try {
      const res = await fetch("data/manifest.json", { cache: "no-cache" });
      state.manifest = await res.json();
    } catch (e) {
      $("#content").innerHTML = `<div class="empty"><b>无法读取 data/manifest.json</b><br>请用本地服务器打开（例如 <code>python3 -m http.server</code>），不要直接双击 index.html。</div>`;
      return;
    }
    await route();
    window.addEventListener("hashchange", route);

    const input = $("#search");
    let timer;
    input.addEventListener("input", () => {
      state.query = input.value.trim();
      $("#search-clear").hidden = !state.query;
      clearTimeout(timer);
      timer = setTimeout(() => {
        if (state.query.length >= 1) globalSearch(state.query);
        else route();
      }, 220);
    });
    input.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && state.query) {
        location.hash = "#/search/" + encodeURIComponent(state.query);
      }
    });
    $("#search-clear").onclick = () => {
      input.value = "";
      state.query = "";
      $("#search-clear").hidden = true;
      route();
    };

    $("#menu-btn").onclick = () => $("#sidebar").classList.toggle("open");

    document.addEventListener("keydown", (e) => {
      const typing = /^(INPUT|TEXTAREA)$/.test(document.activeElement.tagName);
      if (e.key === "/" && !typing) { e.preventDefault(); input.focus(); }
      if (e.key === "Escape" && typing) input.blur();
    });
  }

  document.addEventListener("DOMContentLoaded", init);
})();
