const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const api = require('../monitor-sefaz/model.js');

// DOM mínimo para exercitar os eventos reais da página, sem dependências do site.
class Element {
  constructor(tag = 'div') {
    this.tagName = tag; this.children = []; this.className = ''; this.attributes = {};
    this.dataset = {}; this.events = {}; this.ownText = ''; this.hidden = false;
    this.classList = { toggle: (name, selected) => {
      const names = new Set(this.className.split(' ').filter(Boolean));
      selected ? names.add(name) : names.delete(name); this.className = [...names].join(' ');
    } };
  }
  get firstChild() { return this.children[0]; }
  get textContent() { return this.ownText + this.children.map(child => child.textContent).join(' '); }
  set textContent(text) { this.ownText = String(text); this.children = []; }
  append(...items) { this.children.push(...items); }
  replaceChildren(...items) { this.children = items; this.ownText = ''; }
  setAttribute(key, value) { this.attributes[key] = value; }
  addEventListener(name, handler) { this.events[name] = handler; }
  click() { this.events.click?.(); }
}

function start({ protocol = 'file:', missing = false, fetch } = {}) {
  const ids = ['monitor-uf', 'monitor-source-link', 'monitor-cards', 'monitor-all-states',
    'monitor-results-title', 'monitor-notice', 'monitor-update', 'monitor-refresh'];
  const nodes = Object.fromEntries(ids.map(id => [id, new Element()]));
  const buttons = ['ambos', '55', '65'].map(model => { const button = new Element('button'); button.dataset.model = model; return button; });
  const snapshot = JSON.parse(fs.readFileSync(path.join(__dirname, '../monitor-sefaz/data/status.json'), 'utf8'));
  const store = new Map();
  const sandbox = {
    window: { MonitorSefaz: api, LP_SEFAZ_SNAPSHOT: missing ? undefined : snapshot },
    location: { protocol, search: '', href: protocol === 'file:' ? 'file:///preview/monitor-sefaz/index.html' : 'https://example.test/monitor-sefaz/' },
    document: { hidden: false, getElementById: id => { assert.ok(nodes[id], 'ID inesperado: ' + id); return nodes[id]; },
      createElement: tag => new Element(tag), querySelectorAll: selector => { assert.equal(selector, '[data-model]'); return buttons; }, addEventListener() {} },
    localStorage: { getItem: key => store.get(key), setItem: (key, value) => store.set(key, value) },
    history: { replaceState() {} }, URL, URLSearchParams, AbortController,
    setTimeout: () => 0, clearTimeout() {}, setInterval() {},
    fetch: fetch || (async () => { throw new Error('Sem rede no teste'); })
  };
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../monitor-sefaz/monitor.js'), 'utf8'), sandbox);
  return { nodes, buttons, snapshot };
}

test('filtros reais da interface: RJ, NFC-e, SP, todos e retorno pelo cartão', () => {
  const { nodes, buttons } = start();
  assert.equal(nodes['monitor-uf'].children.length, 28);
  assert.equal(nodes['monitor-uf'].value, 'RJ');
  assert.equal(nodes['monitor-cards'].children.length, 2);
  buttons[2].click(); assert.equal(nodes['monitor-cards'].children.length, 1);
  assert.match(nodes['monitor-cards'].textContent, /NFC-e/);
  nodes['monitor-uf'].value = 'SP'; nodes['monitor-uf'].events.change();
  assert.equal(nodes['monitor-results-title'].textContent, 'São Paulo · SP');
  assert.equal(nodes['monitor-source-link'].href, 'https://sefaz.sonik.com.br/uf/SP?modelo=NFCE');
  nodes['monitor-uf'].value = 'todos'; nodes['monitor-uf'].events.change();
  assert.equal(nodes['monitor-all-states'].children.length, 27);
  assert.equal(nodes['monitor-cards'].hidden, true);
  nodes['monitor-all-states'].children.find(node => node.textContent.startsWith('MG')).click();
  assert.equal(nodes['monitor-results-title'].textContent, 'Minas Gerais · MG');
  assert.equal(nodes['monitor-all-states'].hidden, true);
});

test('sem coleta, a interface oferece links e não inventa situação normal', () => {
  const { nodes } = start({ missing: true });
  assert.match(nodes['monitor-cards'].textContent, /Sem informação/);
  assert.doesNotMatch(nodes['monitor-cards'].textContent, /Operacional/);
  assert.match(nodes['monitor-notice'].textContent, /sem informação válida/);
  assert.equal(nodes['monitor-refresh'].disabled, true);
});

test('falha no feed preserva o horário e não vira queda da SEFAZ', async () => {
  const { nodes, snapshot } = start({ protocol: 'https:' });
  await new Promise(resolve => setImmediate(resolve));
  assert.match(nodes['monitor-notice'].textContent, /Não foi possível carregar/);
  assert.equal(nodes['monitor-refresh'].disabled, false);
  const label = new Date(snapshot.generatedAt).toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo',
    day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit', second: '2-digit' });
  assert.match(nodes['monitor-update'].textContent, new RegExp(label.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')));
});
