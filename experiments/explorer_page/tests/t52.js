// A node with no edge at all: four metabolite nodes are in the graph without one, and a reader who picks one should
// be told that the graph holds nothing to list, rather than left hunting for the filter that hid it.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 150)); };

  const p = await load(), w = p.w;
  await p.tick(1100);
  const idx = w.pgIndex();
  const edgeCount = (i) => idx.start[i + 1] - idx.start[i];
  const lone = idx.nodes.find((n, i) => edgeCount(i) === 0);
  check('the graph holds a node with no edge', Boolean(lone), lone ? lone.id + ' ' + lone.name : 'none found');

  w.pgSelectNode(lone.id);
  await p.tick(900);
  const note = p.text('[data-draw="neighbour-rows"]');
  check('the table says the graph holds nothing to list', /no edge anywhere in the graph/.test(note), note);
  check('and not that a filter hid them', !/None of this node/.test(note) && !/not drawn/.test(note), note);
  check('the detail card still fills in', /Compartment/.test(p.text('[data-draw="detail"]')), p.text('[data-draw="detail"]').slice(0, 80));
  check('the status line counts it honestly', /1 node and 0 edges/.test(p.text('[data-draw="graph-status"]')), p.text('[data-draw="graph-status"]').slice(0, 90));

  // A node with edges must not pick up that sentence.
  const busy = idx.nodes.find((n, i) => edgeCount(i) > 5 && n.type === 'g');
  w.pgSelectNode(busy.id);
  await p.tick(900);
  check('a node with edges says nothing of the kind', !/no edge anywhere/.test(p.text('[data-draw="neighbour-rows"]')), busy.name + ': ' + p.text('[data-draw="neighbour-rows"]').slice(0, 60));

  // A compartment the build gives no name for: the card should say that rather than show a bare letter beside the
  // nine named ones. Naming it is the owner's to decide; saying it has no name is not.
  const inV = idx.nodes.find((n) => String(n.comp) === 'v');
  if (inV) {
    w.pgSelectNode(inV.id);
    await p.tick(1000);
    const field = (/Compartment[^A-Z]*/.exec(p.text('[data-draw="detail"]')) || [''])[0];
    check('an unnamed compartment says it has no name', /gives no name for this compartment/.test(field), inV.name + ': ' + field.slice(0, 90));
  }
  const inC = idx.nodes.find((n) => String(n.comp) === 'c');
  w.pgSelectNode(inC.id);
  await p.tick(900);
  check('and a named one still reads as its name', /cytosol \(c\)/.test(p.text('[data-draw="detail"]')), (/Compartment[^A-Z]*/.exec(p.text('[data-draw="detail"]')) || [''])[0].slice(0, 60));

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
