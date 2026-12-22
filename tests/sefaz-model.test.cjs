const test = require('node:test');
const assert = require('node:assert/strict');
const { UFS, validate, effectiveStatus, selection, sourceUrl } = require('../monitor-sefaz/model.js');
const now = Date.parse('2026-12-22T21:00:00Z');
const entry = { status: 'operacional', checkedAt: new Date(now).toISOString() };
const snapshot = () => ({ schemaVersion: 1, generatedAt: new Date(now).toISOString(), errors: [],
  records: Object.entries(UFS).flatMap(([uf, name]) => ['55', '65'].map(model =>
    ({ uf, name, model, status: 'operacional', authorizer: 'SVRS', checkedAt: new Date(now).toISOString() }))) });

test('consulta antiga nunca aparece verde', () => {
  assert.equal(effectiveStatus({ ...entry, checkedAt: new Date(now - 21 * 60_000).toISOString() }, now), 'desatualizado');
  assert.equal(effectiveStatus(entry, now), 'operacional');
});
test('sem resposta não vira queda confirmada', () => {
  assert.equal(effectiveStatus({ ...entry, status: 'sem-resposta' }, now), 'sem-resposta');
});
test('consulta ausente ou do futuro não aparece operacional', () => {
  assert.equal(effectiveStatus(undefined, now), 'desconhecido');
  assert.equal(effectiveStatus({ ...entry, checkedAt: null }, now), 'desconhecido');
  assert.equal(effectiveStatus({ ...entry, checkedAt: new Date(now + 10 * 60_000).toISOString() }, now), 'desconhecido');
});
test('feed precisa conter as 54 combinações válidas', () => {
  assert.equal(validate(snapshot()).records.length, 54);
  const duplicate = snapshot(); duplicate.records[0] = duplicate.records[1];
  assert.throws(() => validate(duplicate), /duplicado/);
  const incomplete = snapshot(); incomplete.records.pop(); assert.throws(() => validate(incomplete));
  const invalid = snapshot(); invalid.records[0].uf = '__proto__'; assert.throws(() => validate(invalid));
});
test('estado, documento, link direto e preferência', () => {
  assert.deepEqual(selection('?uf=SP&modelo=65', 'RJ'), { uf: 'SP', model: '65' });
  assert.deepEqual(selection('', 'MG'), { uf: 'MG', model: 'ambos' });
  assert.deepEqual(selection('?uf=INVALIDO&modelo=12', null), { uf: 'RJ', model: 'ambos' });
  assert.equal(selection('?uf=todos', null).uf, 'todos');
  assert.equal(sourceUrl('RJ', '65'), 'https://sefaz.sonik.com.br/uf/RJ?modelo=NFCE');
  assert.equal(sourceUrl('todos', '55'), 'https://sefaz.sonik.com.br/');
});
