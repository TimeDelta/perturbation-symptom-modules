// Every in-page link, label and aria reference points at something that exists, before and after a node is picked.
// A jump link to a card that is not there is a silent dead end: the page scrolls nowhere and says nothing.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 300)); } else console.log('ok  ', what, '|', String(saw).slice(0, 150)); };

  const p = await load(), w = p.w;
  await p.tick(1400);
  const sweep = (when) => {
    const broken = p.$$('a[href^="#"]').filter((a) => { const id = a.getAttribute('href').slice(1); return id && !w.document.getElementById(id); }).map((a) => a.textContent.trim().slice(0, 30) + ' -> ' + a.getAttribute('href'));
    const dangling = [];
    p.$$('[aria-labelledby],[aria-describedby],[aria-controls]').forEach((el) => {
      for (const at of ['aria-labelledby', 'aria-describedby', 'aria-controls']) {
        const value = el.getAttribute(at);
        if (value) value.split(/\s+/).forEach((id) => { if (!w.document.getElementById(id)) dangling.push(el.tagName + ' ' + at + ' -> ' + id); });
      }
    });
    const orphans = p.$$('label[for]').filter((l) => !w.document.getElementById(l.getAttribute('for'))).map((l) => l.textContent.trim().slice(0, 24) + ' -> ' + l.getAttribute('for'));
    const links = p.$$('a[href^="#"]').length;
    check(`${when}: every in-page link lands somewhere`, broken.length === 0, broken.join(', ') || links + ' links, all landing');
    check(`${when}: every aria reference names something`, dangling.length === 0, dangling.slice(0, 3).join(' | ') || 'none dangling');
    check(`${when}: every label points at its own control`, orphans.length === 0, orphans.slice(0, 3).join(' | ') || 'none orphaned');
  };

  sweep('at load');
  w.pgSelectNode('GENE:DRD2');
  await p.tick(1300);
  sweep('with a node picked');
  w.pgSelectEntity('symptom', 'insomnia');
  await p.tick(1300);
  sweep('with a symptom picked');

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
