(() => {
  "use strict";
  const api = window.MonitorSefaz;
  const query = id => document.getElementById(id);
  const feed = "https://raw.githubusercontent.com/LuanCRVG/ifsoft/monitor-sefaz-data/status.json";
  let saved = null;
  try { saved = localStorage.getItem("lp-monitor-uf"); } catch { /* Preferência opcional. */ }
  const state = api.selection(location.search, saved);
  let snapshot = null, loading = false, lastError = false, fromFeed = false;
  try { snapshot = api.validate(window.LP_SEFAZ_SNAPSHOT); } catch { /* Exibir sem informação. */ }
  const ufSelect = query("monitor-uf");
  function element(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }
  function icon(name) {
    const node = element("i"); node.dataset.lucide = name; node.setAttribute("aria-hidden", "true"); return node;
  }
  function format(value, date = true) {
    if (!value || !Number.isFinite(Date.parse(value))) return "Não disponível";
    return new Date(value).toLocaleString("pt-BR", { timeZone: "America/Sao_Paulo",
      ...(date ? { day: "2-digit", month: "2-digit", year: "numeric" } : {}),
      hour: "2-digit", minute: "2-digit", second: "2-digit" });
  }
  function record(uf, model) { return snapshot?.records.find(item => item.uf === uf && item.model === model); }
  function statusFor(item) {
    return snapshot?.errors.includes(item?.model) ? "desconhecido" : api.effectiveStatus(item);
  }
  function badge(status, prefix = "") {
    const node = element("span", "monitor-status status-" + status);
    node.append(element("span", "monitor-dot"), element("span", "", prefix + api.STATUSES[status][0]));
    return node;
  }
  function makeCard(model) {
    const item = record(state.uf, model), status = statusFor(item);
    const card = element("article", "monitor-card status-" + status);
    const name = model === "55" ? "NF-e" : "NFC-e";
    const top = element("div", "monitor-card-top"), documentLabel = element("div", "monitor-document");
    const symbol = element("span"); symbol.append(icon(model === "55" ? "file-text" : "receipt-text"));
    const title = element("div"); title.append(element("h3", "", name), element("p", "", "Modelo " + model + " · Produção"));
    documentLabel.append(symbol, title); top.append(documentLabel, badge(status));
    const heading = element("p", "monitor-state-heading"); heading.append(icon(api.STATUSES[status][2]), element("span", "", api.STATUSES[status][0]));
    card.append(top, heading, element("p", "monitor-card-description", api.STATUSES[status][1]));
    const metadata = element("dl");
    for (const [label, value] of [["Autorizador", item?.authorizer || "Não informado"], [item?.timeBasis === "painel" ? "Verificação do painel-fonte" : "Última consulta da fonte", format(item?.checkedAt)]]) {
      const line = element("div"); line.append(element("dt", "", label), element("dd", "", value)); metadata.append(line);
    }
    const link = element("a", "", "Ver " + name + " na fonte");
    link.href = api.sourceUrl(state.uf, model); link.target = "_blank"; link.rel = "noopener noreferrer"; link.append(icon("arrow-up-right"));
    card.append(metadata, link); return card;
  }
  function selectedModels() { return state.model === "ambos" ? ["55", "65"] : [state.model]; }
  function render() {
    ufSelect.value = state.uf;
    document.querySelectorAll("[data-model]").forEach(button => button.setAttribute("aria-pressed", String(button.dataset.model === state.model)));
    const all = state.uf === "todos", cards = query("monitor-cards"), grid = query("monitor-all-states");
    cards.hidden = all; grid.hidden = !all;
    cards.replaceChildren(); grid.replaceChildren();
    query("monitor-results-title").textContent = all ? "Todos os estados" : api.UFS[state.uf] + " · " + state.uf;
    query("monitor-source-link").href = api.sourceUrl(state.uf, state.model);
    cards.classList.toggle("is-single", state.model !== "ambos");
    if (all) {
      for (const [uf, name] of Object.entries(api.UFS)) {
        const button = element("button", "monitor-state-button"); button.type = "button";
        const heading = element("h3"); heading.append(element("span", "", uf), element("strong", "", name));
        const models = element("div", "monitor-state-models");
        selectedModels().forEach(model => models.append(badge(statusFor(record(uf, model)), (model === "55" ? "NF-e" : "NFC-e") + " · ")));
        button.append(heading, models); button.addEventListener("click", () => { state.uf = uf; updateSelection(); }); grid.append(button);
      }
    } else selectedModels().forEach(model => cards.append(makeCard(model)));
    const relevant = snapshot?.records.filter(item => (all || item.uf === state.uf) && selectedModels().includes(item.model)) || [];
    const old = relevant.some(item => statusFor(item) === "desatualizado");
    const unavailable = !snapshot || relevant.some(item => statusFor(item) === "desconhecido");
    const notice = query("monitor-notice");
    const messages = [];
    if (location.protocol === "file:") messages.push("Arquivo local: exibindo a coleta incluída no projeto. A atualização automática funciona no site publicado.");
    else if (lastError) messages.push("Não foi possível carregar uma nova coleta. A consulta exibida mantém seu horário original; você pode conferir a fonte pelo link acima.");
    else if (!fromFeed) messages.push("Exibindo a coleta incluída no site enquanto buscamos a atualização automática.");
    if (old) messages.push("Há consultas antigas: a situação atual desses serviços não está confirmada.");
    if (unavailable) messages.push("Há serviços sem informação válida. Isso não significa que a SEFAZ esteja fora do ar.");
    notice.textContent = messages.join(" "); notice.hidden = !messages.length;
    query("monitor-update").textContent = snapshot ? "Coleta do painel: " + format(snapshot.generatedAt) : "Nenhuma coleta disponível";
    query("monitor-refresh").disabled = loading || location.protocol === "file:";
    if (window.lucide) window.lucide.createIcons();
  }
  function updateSelection() {
    try { localStorage.setItem("lp-monitor-uf", state.uf); } catch { /* Continuar sem persistir. */ }
    try {
      const url = new URL(location.href); url.searchParams.set("uf", state.uf);
      if (state.model === "ambos") url.searchParams.delete("modelo"); else url.searchParams.set("modelo", state.model);
      history.replaceState(null, "", url);
    } catch { /* Filtros continuam funcionando em arquivo local. */ }
    render();
  }
  async function refresh() {
    if (loading || location.protocol === "file:") return;
    loading = true; render();
    const controller = new AbortController(), timeout = setTimeout(() => controller.abort(), 12_000);
    try {
      const response = await fetch(feed + "?t=" + Math.floor(Date.now() / 60_000), { cache: "no-store", credentials: "omit", signal: controller.signal });
      if (!response.ok) throw new Error("Feed indisponível");
      const latest = api.validate(await response.json());
      if (Date.parse(latest.generatedAt) > Date.now() + 300_000) throw new Error("Horário inválido");
      if (!snapshot || Date.parse(latest.generatedAt) >= Date.parse(snapshot.generatedAt)) { snapshot = latest; fromFeed = true; }
      lastError = false;
    } catch { lastError = true; }
    finally { clearTimeout(timeout); loading = false; render(); }
  }
  ufSelect.replaceChildren(element("option", "", "Todos os estados")); ufSelect.firstChild.value = "todos";
  Object.entries(api.UFS).forEach(([uf, name]) => { const option = element("option", "", name + " (" + uf + ")"); option.value = uf; ufSelect.append(option); });
  ufSelect.addEventListener("change", () => { state.uf = ufSelect.value; updateSelection(); });
  document.querySelectorAll("[data-model]").forEach(button => button.addEventListener("click", () => { state.model = button.dataset.model; updateSelection(); }));
  query("monitor-refresh").addEventListener("click", refresh);
  render(); refresh();
  setInterval(() => { if (!document.hidden) { render(); refresh(); } }, 60_000);
  document.addEventListener("visibilitychange", () => { if (!document.hidden) { render(); refresh(); } });
})();
