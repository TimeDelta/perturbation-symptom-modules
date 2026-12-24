// Every chart on the page, at three window widths, checked for geometry a browser would refuse to draw: a
// coordinate that is not a number, a negative size, or NaN inside a path or a transform. Nothing had swept the
// charts at a phone's width before.
const load = require('./harness');

const geometry = (p) => {
  const bad = [];
  for (const svg of p.$$('svg')) {
    const holder = svg.closest('[data-draw]');
    const owner = holder ? holder.getAttribute('data-draw') : '(no drawing)';
    for (const el of [svg, ...svg.querySelectorAll('*')]) {
      // A negative coordinate is ordinary in SVG (a grid line drawn upward, a hit area lifted above its row), so
      // what counts is a coordinate that is not a number at all, and a size a browser would refuse.
      for (const name of ['x', 'y', 'cx', 'cy', 'x1', 'x2', 'y1', 'y2']) {
        const v = el.getAttribute(name);
        if (v === null || v === '') continue;
        if (!Number.isFinite(+v)) bad.push(`${owner}: ${el.tagName} ${name}=${v}`);
      }
      for (const name of ['width', 'height', 'r']) {
        const v = el.getAttribute(name);
        if (v === null || v === '' || /%$/.test(v)) continue;
        if (!Number.isFinite(+v) || +v < 0) bad.push(`${owner}: ${el.tagName} ${name}=${v}`);
      }
      const d = el.getAttribute('d'), t = el.getAttribute('transform');
      if (d && /NaN|Infinity/.test(d)) bad.push(`${owner}: path ${d.slice(0, 50)}`);
      if (t && /NaN|Infinity/.test(t)) bad.push(`${owner}: transform ${t}`);
    }
  }
  return bad;
};

(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 120)); };

  for (const width of [380, 600, 1920]) {
    const p = await load({ width });
    await p.tick(900);
    // A node that fills every card: a gene with cell-class values, descriptors, drugs, evidence and neighbours.
    p.w.pgSelectNode('GENE:DRD2');
    await p.tick(900);
    const svgs = p.$$('svg').length;
    const bad = geometry(p);
    check(`every chart draws at ${width} pixels`, svgs > 20, svgs + ' drawings');
    check(`no chart has geometry a browser would refuse at ${width} pixels`, bad.length === 0, bad.slice(0, 4).join(' | ') || 'clean');
    check(`nothing faulted at ${width} pixels`, p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  }

  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
