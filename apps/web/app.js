'use strict';
const form = document.querySelector('#tax-form');
const el = (selector) => document.querySelector(selector);
const demo = {assessment_year:'2026-27', salary:'1500000', interest:'20000', deduction_80c:'150000', resident_under_60:true, ordinary_income_only:true, old_regime_legally_available:true};
const demoCsv = 'category,amount\nsalary,1000000\nsalary,500000\ninterest,20000\n';
const labels = {salary:'Salary', interest:'Interest', deduction_80c:'80C deduction'};
let input = null, csv = '', verified = new Set(), report = null, sequence = 0;
const money = (value) => '₹' + new Intl.NumberFormat('en-IN', {maximumFractionDigits: 2}).format(Number(value));
function node(tag, text, className) { const item = document.createElement(tag); if (text !== undefined) item.textContent = text; if (className) item.className = className; return item; }
function showError(text) { const e = el('#error'); e.hidden = !text; e.textContent = text || ''; }
function currentInput() { const f = form.elements; return {assessment_year:f.assessment_year.value, salary:f.salary.value.trim(), interest:f.interest.value.trim(), deduction_80c:f.deduction_80c.value.trim(), resident_under_60:f.resident_under_60.checked, ordinary_income_only:f.ordinary_income_only.checked, old_regime_legally_available:f.old_regime_legally_available.checked}; }
function resetResults() {
  ++sequence; input = null; report = null;
  for (const id of ['#new-tax','#old-tax','#preferred']) el(id).textContent = '—';
  el('#savings').textContent = 'Calculate to compare regimes';
  el('#comparison-content').textContent = 'Enter your details and calculate to see a breakdown.';
  el('#readiness-title').textContent = 'Review needed';
  el('#readiness-copy').textContent = 'Evidence has not been reviewed yet. This is not an official filing check.';
  el('#evidence-list').replaceChildren(); el('#reconciliation-list').replaceChildren();
  el('#evidence-status').textContent = csv ? 'Calculate your estimate to review the loaded CSV.' : 'No evidence loaded yet. Your file is only held in memory.';
  el('#download').disabled = true;
}
async function post(path, data) {
  const response = await fetch(path, {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(data)});
  const json = await response.json();
  if (!response.ok) throw new Error(typeof json.detail === 'string' ? json.detail : 'Please check your inputs and try again.');
  return json;
}
function renderCalculation(result) {
  el('#new-tax').textContent = money(result.new.total_tax_rounded);
  el('#old-tax').textContent = result.old ? money(result.old.total_tax_rounded) : 'Unavailable';
  el('#preferred').textContent = result.old ? (result.lower_calculated_regime === 'tie' ? 'Equal estimates' : result.lower_calculated_regime === 'new' ? 'New regime' : 'Old regime') : 'New regime only';
  el('#savings').textContent = result.old ? `${money(Math.abs(Number(result.new.total_tax_rounded)-Number(result.old.total_tax_rounded)))} difference in estimated tax` : 'Old regime not confirmed as available';
  const table = node('table', undefined, 'comparison-table');
  const head = node('tr'); ['Breakdown', 'New regime', 'Old regime'].forEach(v => head.append(node('th',v))); table.append(head);
  [['Taxable income','taxable_income'], ['Slab tax','slab_tax'], ['Rebate & marginal relief','rebate_and_marginal_relief'], ['Health & education cess','cess'], ['Estimated total','total_tax_rounded']].forEach(([title, key]) => { const row = node('tr'); row.append(node('td',title),node('td',money(result.new[key])),node('td',result.old ? money(result.old[key]) : '—')); table.append(row); });
  el('#comparison-content').replaceChildren(table);
}
async function refreshReview() {
  if (!input || !csv) return;
  const token = ++sequence;
  try {
    const result = await post('/review', {tax_input:input, csv, verified_rows:[...verified]});
    if (token !== sequence) return;
    report = {tax_input: input, ...result};
    renderEvidence(result);
    el('#download').disabled = false;
  } catch (error) {
    if (token !== sequence) return;
    report = null; el('#download').disabled = true; el('#evidence-list').replaceChildren(); el('#reconciliation-list').replaceChildren(); el('#evidence-status').textContent = error.message;
    el('#readiness-title').textContent = 'Review blocked'; el('#readiness-copy').textContent = 'The evidence could not be reviewed. Fix the CSV and try again.';
  }
}
function renderEvidence(result) {
  el('#evidence-status').textContent = result.evidence.length ? `${result.evidence.length} extracted rows · Verify each value against your source` : 'No rows found. Add evidence to begin review.';
  const list = el('#evidence-list'); list.replaceChildren();
  for (const row of result.evidence) {
    const label = node('label', undefined, 'evidence-row');
    const check = node('input'); check.type = 'checkbox'; check.className = 'evidence-check'; check.checked = row.verified; check.setAttribute('aria-label', `Verify ${labels[row.category]} on row ${row.row}`);
    check.addEventListener('change', () => { if (check.checked) verified.add(row.row); else verified.delete(row.row); refreshReview(); });
    label.append(check,node('span',labels[row.category]),node('small',`Row ${row.row} · ${row.document_id}`),node('span',money(row.value),'amount')); list.append(label);
  }
  const recon = el('#reconciliation-list'); recon.replaceChildren();
  if (result.reconciliation.length) recon.append(node('p','RECONCILIATION','recon-title'));
  for (const item of result.reconciliation) {
    const row = node('div',undefined,'recon-row');
    row.append(node('span',labels[item.category]),node('span',`Source ${money(item.source)} · Entered ${money(item.proposed)}`,'amount'),node('span',item.status === 'matched' ? 'Matched' : `Difference ${money(item.difference)}`,item.status === 'matched' ? 'matched' : 'unresolved')); recon.append(row);
  }
  const status = result.readiness;
  el('#readiness-title').textContent = status.status === 'blocked' ? 'Review blocked' : 'Professional review needed';
  el('#readiness-copy').textContent = status.status === 'blocked' ? `${status.unverified_rows} unverified rows · ${status.unresolved_discrepancies} discrepancies. Resolve these before continuing.` : 'Evidence matches, but missing sources, eligibility and official filing requirements have not been validated.';
}
form.addEventListener('input', () => { showError(''); resetResults(); });
form.addEventListener('submit', async event => {
  event.preventDefault(); showError(''); resetResults(); const candidate = currentInput(); const token = ++sequence;
  try { const result = await post('/calculate', candidate); if (token !== sequence) return; input = candidate; renderCalculation(result); if (csv) await refreshReview(); }
  catch(error) { if (token === sequence) showError(error.message); }
});
async function loadCsv(text) { csv = text; verified.clear(); report = null; el('#download').disabled = true; if (input) await refreshReview(); else el('#evidence-status').textContent = 'CSV loaded. Calculate your estimate to review it.'; }
el('#csv-file').addEventListener('change', async event => { const file = event.target.files[0]; if (!file) return; if (file.size > 1000000) { csv = ''; verified.clear(); resetResults(); el('#evidence-status').textContent = 'File exceeds the 1 MB limit.'; event.target.value = ''; return; } try { await loadCsv(await file.text()); } catch { el('#evidence-status').textContent = 'Could not read the file.'; } event.target.value = ''; });
el('#demo-csv').addEventListener('click', () => loadCsv(demoCsv));
el('#download').addEventListener('click', () => { if (!report) return; const blob = new Blob([JSON.stringify(report, null, 2)],{type:'application/json'}); const url = URL.createObjectURL(blob); const a = node('a'); a.href=url; a.download='taxsetu-internal-review.json'; a.click(); URL.revokeObjectURL(url); });
el('#theme').addEventListener('click', () => { document.documentElement.dataset.theme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'; });
function resetDemo() { for (const [key,value] of Object.entries(demo)) { if (typeof value === 'boolean') form.elements[key].checked = value; else form.elements[key].value = value; } csv = ''; verified.clear(); showError(''); resetResults(); form.requestSubmit(); }
el('#load-demo').addEventListener('click', resetDemo);
resetDemo();
