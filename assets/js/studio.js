/* Word Studio — import / edit collections in the browser, export JSON. */
(() => {
  "use strict";
  const LS_PREFIX = "wordlist:override:";
  const $ = (s) => document.querySelector(s);
  const state = { manifest: null, meta: null, coll: null, dirty: false };

  const esc = (s) => String(s == null ? "" : s)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

  function toast(msg, ms = 2200) {
    const t = $("#toast");
    t.textContent = msg;
    t.hidden = false;
    clearTimeout(toast._t);
    toast._t = setTimeout(() => (t.hidden = true), ms);
  }
  function status(msg, cls) {
    const s = $("#status");
    s.textContent = msg || "";
    s.className = "status" + (cls ? " " + cls : "");
  }
  const slug = (s) => s.toLowerCase().trim().replace(/[^\w\u4e00-\u9fa5]+/g, "-").replace(/^-|-$/g, "") || "group";

  /* ---- parse textarea ---------------------------------------------------- */
  function parse(text) {
    const out = [];
    text.split(/\r?\n/).forEach((line) => {
      const raw = line.trim();
      if (!raw || raw.startsWith("#")) return;
      let parts;
      if (raw.includes("\t")) parts = raw.split("\t");
      else if (raw.includes("|")) parts = raw.split("|");
      else if (/[｜]/.test(raw)) parts = raw.split("｜");
      else parts = [raw];
      const clean = parts.map((p) => p.trim());
      const en = clean[0] || "";
      if (!en) return;
      out.push({
        en,
        pos: clean[1] || "",
        zh: clean[2] || "",
        ex: clean[3] || ""
      });
    });
    return out;
  }

  /* ---- load -------------------------------------------------------------- */
  async function loadManifest() {
    const res = await fetch("data/manifest.json", { cache: "no-cache" });
    state.manifest = await res.json();
    const sel = $("#coll-select");
    sel.innerHTML = "";
    const colls = (s) => (s.groups ? s.groups.flatMap((g) => g.collections) : s.collections);
    state.manifest.sections.forEach((s) => {
      const og = document.createElement("optgroup");
      og.label = s.title;
      colls(s).forEach((c) => {
        const o = document.createElement("option");
        o.value = c.id;
        o.textContent = `${s.title} · ${c.title}`;
        og.appendChild(o);
      });
      sel.appendChild(og);
    });
  }

  async function pickCollection(id) {
    let coll = null;
    try {
      const raw = localStorage.getItem(LS_PREFIX + id);
      if (raw) coll = JSON.parse(raw);
    } catch (e) { /* ignore */ }
    if (!coll) {
      for (const s of state.manifest.sections) {
        const list = s.groups ? s.groups.flatMap((g) => g.collections) : s.collections;
        const c = list.find((x) => x.id === id);
        if (c) { state.meta = c; break; }
      }
      const res = await fetch(state.meta.file, { cache: "no-cache" });
      coll = await res.json();
    }
    state.coll = coll;
    state.coll.groups = (state.coll.groups || []).map((g, i) => ({
      ...g,
      id: g.id || "g" + i,
      title: g.title || "Group " + (i + 1),
      words: g.words || []
    }));
    renderGroupSelect();
    renderGroupList();
  }

  function renderGroupSelect() {
    const sel = $("#group-select");
    sel.innerHTML = "";
    state.coll.groups.forEach((g) => {
      const o = document.createElement("option");
      o.value = g.id;
      o.textContent = `${g.title} (${g.words.length})`;
      sel.appendChild(o);
    });
  }

  function renderGroupList() {
    const total = state.coll.groups.reduce((n, g) => n + g.words.length, 0);
    $("#coll-meta").textContent =
      `${state.coll.title} · ${state.coll.groups.length} 组 · ${total} 词`;
    $("#glist").innerHTML = state.coll.groups.map((g) =>
      `<div class="grow"><span>${esc(g.title)}</span><small>${g.words.length}</small></div>`
    ).join("") || `<div class="empty">还没有分组</div>`;
  }

  /* ---- apply ------------------------------------------------------------- */
  function apply() {
    const words = parse($("#paste").value);
    if (!words.length) { status("没有解析到单词，检查一下粘贴内容。", "err"); return; }

    const mode = document.querySelector('input[name="mode"]:checked').value;
    const newName = $("#new-group").value.trim();

    let group;
    if (newName) {
      group = state.coll.groups.find((g) => g.title === newName);
      if (!group) {
        group = { id: slug(newName), title: newName, words: [] };
        state.coll.groups.push(group);
      }
    } else {
      group = state.coll.groups.find((g) => g.id === $("#group-select").value);
      if (!group) { status("请选择一个分组。", "err"); return; }
    }

    if (mode === "replace") group.words = [];
    const seen = new Set(group.words.map((w) => w.en.toLowerCase()));
    let added = 0, skipped = 0;
    words.forEach((w) => {
      if (seen.has(w.en.toLowerCase())) { skipped++; return; }
      seen.add(w.en.toLowerCase());
      group.words.push(w);
      added++;
    });

    localStorage.setItem(LS_PREFIX + state.coll.id, JSON.stringify(state.coll));
    state.dirty = true;
    renderGroupSelect();
    renderGroupList();
    $("#paste").value = "";
    $("#new-group").value = "";
    status(`已加入「${group.title}」：新增 ${added} 个${skipped ? `，跳过重复 ${skipped} 个` : ""}。已保存在本浏览器，记得导出 JSON。`, "ok");
    toast(`+${added} 词`);
  }

  function download() {
    const blob = new Blob([JSON.stringify(state.coll, null, 1)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = state.coll.id + ".json";
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    status(`已导出 ${state.coll.id}.json — 覆盖仓库中对应文件后提交即可。`, "ok");
  }

  async function reset() {
    localStorage.removeItem(LS_PREFIX + state.coll.id);
    await pickCollection(state.coll.id);
    status("已重置为仓库里的原始版本。", "ok");
    toast("已重置");
  }

  /* ---- init -------------------------------------------------------------- */
  async function init() {
    try {
      await loadManifest();
    } catch (e) {
      document.querySelector(".studio").innerHTML =
        `<div class="empty"><b>读不到 data/manifest.json</b><br>请用本地服务器打开：<code>python3 -m http.server</code></div>`;
      return;
    }
    const sel = $("#coll-select");
    sel.value = "starters";
    if (!sel.value) sel.selectedIndex = 0;

    $("#coll-select").addEventListener("change", (e) => pickCollection(e.target.value));
    $("#btn-apply").onclick = apply;
    $("#btn-download").onclick = download;
    $("#btn-reset").onclick = reset;
    window.addEventListener("beforeunload", (e) => {
      if (state.dirty) { e.preventDefault(); e.returnValue = ""; }
    });
    await pickCollection(sel.value);
  }

  document.addEventListener("DOMContentLoaded", init);
})();
