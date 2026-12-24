const load = require('./harness');
(async () => { const p = await load();
 for (const id of ['PROTEIN:DRD2', 'GENE:DRD2', 'PROTEIN:GNB2']) { p.w.pgSelectNode(id); await p.tick(); const el = p.$('[data-draw="node-evidence"]'); console.log(id, el.textContent.slice(0, 420), '| rows', el.querySelectorAll('tbody tr').length); 
  const f = el.querySelector('input'); if (f) { f.value = 'haloperidol psychosis'; f.dispatchEvent(new p.w.Event('input')); console.log(el.querySelector('label span').textContent, [...el.querySelectorAll('tbody tr')].filter((t) => !t.hidden).map((t) => t.textContent)); } }
 // A verdict for the suite: the evidence card and its filter are printed above for reading; what decides the run is
 // that nothing faulted and nothing was written outside a drawing (the loading-times line is the page's own note).
 const stray = p.stray.filter((s) => !/Loading times/.test(s));
 if (p.errors.length || stray.length) { console.log('FAIL the evidence card faulted |', p.errors.slice(0, 2).join(' | ') || stray.slice(0, 2).join(' | ')); console.log('1 failed'); process.exit(1); }
 console.log('ok   the evidence card and its filter ran with no fault and no stray write');
 console.log('all passed'); process.exit(0); })();
