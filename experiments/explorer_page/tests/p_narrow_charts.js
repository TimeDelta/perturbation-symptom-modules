const load = require('./harness');
(async () => {
  const p = await load({ width: 380 }), w = p.w;
  await p.tick(900);
  w.pgSelectNode('GENE:DRD2');
  await p.tick(900);
  const bad = [];
  for (const svg of p.$$('svg')) {
    const owner = (svg.closest('[data-draw]') || {}).getAttribute ? svg.closest('[data-draw]').getAttribute('data-draw') : '(none)';
    for (const el of [svg, ...svg.querySelectorAll('*')]) {
      for (const name of ['x', 'y', 'cx', 'cy', 'width', 'height', 'r', 'x1', 'x2', 'y1', 'y2']) {
        const v = el.getAttribute && el.getAttribute(name);
        if (v === null || v === '') continue;
        const n = +v;
        if (!Number.isFinite(n) || n < -1) bad.push(`${owner} ${el.tagName}.${name}=${v}`);
      }
      const d = el.getAttribute && el.getAttribute('d');
      if (d && /NaN|Infinity/.test(d)) bad.push(`${owner} path d has ${d.slice(0, 40)}`);
      const t = el.getAttribute && el.getAttribute('transform');
      if (t && /NaN|Infinity/.test(t)) bad.push(`${owner} transform ${t}`);
    }
  }
  console.log('svgs', p.$$('svg').length, '| bad attributes', bad.length);
  console.log(bad.slice(0, 12).join('\n') || 'none');
  console.log('faults', p.errors.length, p.errors.slice(0, 3).join(' | '), '| stray', p.stray.length, p.stray.slice(0, 2).join(' | '));
  process.exit(0);
})();
