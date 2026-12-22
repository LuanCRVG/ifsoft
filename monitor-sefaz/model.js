(function (root) {
  "use strict";
  const UFS = {
    AC: "Acre", AL: "Alagoas", AM: "Amazonas", AP: "Amapá", BA: "Bahia", CE: "Ceará",
    DF: "Distrito Federal", ES: "Espírito Santo", GO: "Goiás", MA: "Maranhão", MG: "Minas Gerais",
    MS: "Mato Grosso do Sul", MT: "Mato Grosso", PA: "Pará", PB: "Paraíba", PE: "Pernambuco",
    PI: "Piauí", PR: "Paraná", RJ: "Rio de Janeiro", RN: "Rio Grande do Norte", RO: "Rondônia",
    RR: "Roraima", RS: "Rio Grande do Sul", SC: "Santa Catarina", SE: "Sergipe", SP: "São Paulo", TO: "Tocantins"
  };
  const STATUSES = {
    operacional: ["Operacional", "Resposta normal na consulta da fonte.", "circle-check"],
    lentidao: ["Lentidão", "A fonte detectou resposta lenta. Isso não confirma uma queda.", "timer"],
    "sem-resposta": ["Sem resposta", "A fonte não obteve resposta; não é confirmação de indisponibilidade.", "circle-help"],
    indisponivel: ["Indisponível", "Indisponibilidade informada pela fonte. Confira o painel original.", "circle-x"],
    desconhecido: ["Sem informação", "Não há uma consulta válida disponível para este serviço.", "circle-help"],
    desatualizado: ["Desatualizado", "A consulta tem mais de 20 minutos. Confira a situação na fonte.", "clock-alert"]
  };
  function validate(snapshot) {
    if (!snapshot || snapshot.schemaVersion !== 1 || !Number.isFinite(Date.parse(snapshot.generatedAt)) ||
        !Array.isArray(snapshot.records) || snapshot.records.length !== 54 || !Array.isArray(snapshot.errors) ||
        snapshot.errors.some(model => !["55", "65"].includes(model))) throw new Error("Formato do feed inválido");
    const seen = new Set();
    for (const record of snapshot.records) {
      if (!record || !Object.hasOwn(UFS, record.uf) || !["55", "65"].includes(record.model) ||
          !["operacional", "lentidao", "sem-resposta", "indisponivel", "desconhecido"].includes(record.status) ||
          typeof record.authorizer !== "string" || record.authorizer.length > 100 ||
          (record.timeBasis !== undefined && !["consulta", "painel"].includes(record.timeBasis)) ||
          (record.checkedAt !== null && (typeof record.checkedAt !== "string" || !Number.isFinite(Date.parse(record.checkedAt))))) {
        throw new Error("Registro inválido");
      }
      const key = record.uf + record.model;
      if (seen.has(key)) throw new Error("Registro duplicado");
      seen.add(key);
    }
    return snapshot;
  }
  function effectiveStatus(record, now = Date.now()) {
    if (!record || !record.checkedAt || !Object.hasOwn(STATUSES, record.status)) return "desconhecido";
    const checked = Date.parse(record.checkedAt);
    if (!Number.isFinite(checked) || checked > now + 5 * 60_000) return "desconhecido";
    if (now - checked > 20 * 60_000) return "desatualizado";
    return record.status;
  }
  function sourceUrl(uf, model) {
    const path = Object.hasOwn(UFS, uf) ? "uf/" + uf : "";
    return "https://sefaz.sonik.com.br/" + path + (model === "65" ? "?modelo=NFCE" : "");
  }
  function selection(search, saved) {
    const params = new URLSearchParams(search);
    const uf = params.get("uf") || saved || "RJ";
    return { uf: Object.hasOwn(UFS, uf) || uf === "todos" ? uf : "RJ",
      model: ["55", "65"].includes(params.get("modelo")) ? params.get("modelo") : "ambos" };
  }
  const api = { UFS, STATUSES, validate, effectiveStatus, sourceUrl, selection };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.MonitorSefaz = Object.freeze(api);
})(typeof globalThis !== "undefined" ? globalThis : this);
