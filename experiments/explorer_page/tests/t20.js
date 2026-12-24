// Four reader tasks, end to end, as someone who has never seen the page would do them.
const load = require('./harness');
(async () => {
  const p = await load(), w = p.w;
  await p.tick(700);
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 160)); } else console.log('ok  ', what, '|', String(saw).slice(0, 110)); };

  // 1. Which drugs relieve insomnia?
  p.type('#pg-search', 'insomnia'); await p.tick(200);
  const first = p.$('[data-draw="matches"] button');
  check('insomnia is found', /insomnia/.test(first ? first.textContent : ''), first && first.textContent);
  first.click(); await p.tick(700);
  const parts = p.$$('[data-draw="entity-parts"] button').map((b) => b.textContent);
  check('its parts are offered', parts.some((t) => /relieve/.test(t)), parts.join(' / '));
  p.$$('[data-draw="entity-parts"] button').find((b) => /relieve/.test(b.textContent)).click(); await p.tick(700);
  const body = p.text('[data-draw="entity-body"]');
  check('the relieving drugs are listed', /relieve/i.test(body) && /\d/.test(body), body.replace(/\s+/g, ' ').slice(0, 110));

  // 2. What does haloperidol act on, and with what sign?
  p.type('#pg-search', 'haloperidol'); await p.tick(200);
  p.$('[data-draw="matches"] button').click(); await p.tick(700);
  const drugBody = p.text('[data-draw="entity-body"]').replace(/\s+/g, ' ');
  check('haloperidol lists where it acts', /Where it acts|acts on/i.test(drugBody), drugBody.slice(0, 110));
  check('with a sign', /Sign/.test(drugBody), drugBody.slice(drugBody.search(/Sign/) - 40, drugBody.search(/Sign/) + 60));

  // 3. What stands behind one of DRD2's edges?
  w.pgSelectNode('GENE:DRD2'); await p.tick(700);
  const sourceButton = p.$$('[data-draw="neighbour-rows"] button').find((b) => /^(OmniPath|CollecTRI|Human-GEM|[a-z])/.test(b.textContent.trim()));
  check('a neighbour row offers its source', !!sourceButton, sourceButton && sourceButton.textContent);
  if (sourceButton) {
    sourceButton.click(); await p.tick(300);
    const note = p.text('[data-draw="neighbour-rows"] .pg-edge-row') || '';
    check('the note says what stands behind it', /Source in the edge file/.test(note), note.replace(/\s+/g, ' ').slice(0, 110));
  }

  // 4. What rests on a paper?
  p.type('#pg-search', '33199904'); await p.tick(250);
  const paperButton = p.$('[data-draw="matches"] button');
  check('a PubMed number is found', /PMID 33199904/.test(paperButton ? paperButton.textContent : ''), paperButton && paperButton.textContent);
  paperButton.click(); await p.tick(800);
  const paperBody = p.text('[data-draw="paper-body"]').replace(/\s+/g, ' ');
  check('its edges are listed', /names this paper/.test(paperBody), paperBody.slice(0, 110));
  // The drawing is on canvas past about 500 nodes, so the mark is read from the drawing's own mark rather than the SVG.
  const made = w.pgGraphMade, mark = made && made.markOf && made.markOf();
  const marked = made && made.usesCanvas ? mark && mark.nodes.size : p.$$('#pg-graph-box .pg-links line.pg-near').length;
  check('its edges stand out in the drawing', !!marked, (made && made.usesCanvas ? 'canvas, nodes ' : 'svg, lines ') + marked);

  console.log('fails', fails, p.errors.slice(0, 2), p.stray.filter((s) => !/Loading times/.test(s)));
  process.exit(fails ? 1 : 0);
})();
